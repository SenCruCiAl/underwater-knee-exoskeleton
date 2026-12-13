"""
E10: checks asked for by the editor (A2, A4a-e). Run after E1 and E9.

A2   Knee water-load power with default coefficients (drag x1; added mass x1 and x0.65), 3 seeds.
A4a  E1 power-flow table: every term of the battery sum, plus the two terms the model leaves out
     (braking power that is discarded instead of regenerated; gearbox and clutch loss, not modeled).
A4b  GaN with a 100 ns dead time (one open GaN drive uses 100 ns) instead of 15 ns.
A4c  A continuous PI cable-force loop (same trigger and phase logic, same converters) in place of the
     once-per-cycle iterative law, 3 seeds.
A4d  A fast-event detector: gyro-rate threshold crossing at 50 % of the peak knee extension rate, for the five
     IMUs of E3 and a noise-density sweep, on the logged true knee rate (detector level, not closed loop).
A4e  Joint (full-factorial) sensitivity of the E1 results to Si Qrr x convection h x drag, 27 combinations.

    python e10_editor_tasks.py      (~10 min on 12 workers)  ->  results/e10_editor_tasks.json, results/e10_log.txt
"""
import json
import os
from multiprocessing import Pool

import numpy as np

import e1_power_stage as e1
from e2_loadcell_adc import ADCS
from e3_imu_trigger import IMUS
from e5_robustness import adc, ci95
from exo_controller import KneeExoController
from exo_params import K_CABLE, R_PULLEY, x_free
from exp_common import OUT, ProbeSim, run

SEEDS = [1, 2, 3]
SI, GAN = "Si: Infineon BSC035N10NS5 (100 V OptiMOS 5)", "GaN: EPC2218 (100 V eGaN)"
POOL = e1.ENVIRONMENTS["pool water 27 C, 0.46 m/s"]
OVERRIDES = {"SET_mode_0noexo_1off_2on": 2, "SET_kinematics_0paper_1fixed": 1.0, "SET_Fpk_target_N": 160.0,
             "SET_assist_onset_shift_pct": 0.0}
CYCLE_S = 2.347


# ----------------------------------------------------------------------------- A2
def knee_power(spec):
    """Net knee-servo power (W, right leg), no exo, 10-70 s (as in E9)."""
    drag, added, seed = spec
    s = ProbeSim(seed=seed, water=(drag, added))
    s.reset(overrides={"SET_mode_0noexo_1off_2on": 0, "SET_kinematics_0paper_1fixed": 1.0})
    leg, p = s.legs["R"], []
    for i in range(int(70 / s.dt)):
        s.step()
        if i * s.dt > 10:
            p.append(s.d.ctrl[leg.a_knee] * s.d.qvel[leg.v_knee])
    return dict(drag=drag, added=added, seed=seed, knee_power_W=float(np.mean(p)))


# ----------------------------------------------------------------------------- A4a, A4b
def battery(m, dev, fsw, env=POOL):
    el = e1.electrical(m)
    r = e1.simulate(dev, fsw, el, m["t"], env)
    terms = dict(p_mech=float(np.mean(np.maximum(el["p_mech"], 0))), p_cu=float(np.mean(el["p_cu"])),
                 p_ripple=float(r["p_ripple"]), p_inv=float(r["p_inv_avg"]), p_idle=e1.P_IDLE)
    return dict(terms, p_batt=sum(terms.values()), tj_max=float(r["tj_max"]), loss_split=r["loss_split"])


def power_flow(m):
    el = e1.electrical(m)
    rows = {f"{tag} @ {f / 1e3:.0f} kHz": battery(m, e1.DEVICES[name], f)
            for tag, name, f in (("Si", SI, 20e3), ("GaN", GAN, 20e3), ("GaN", GAN, 40e3))}
    brake = float(-np.mean(np.minimum(el["p_mech"], 0)))   # mean braking power, discarded (no regeneration)
    return dict(rows=rows, braking_power_discarded_W=brake, gearbox_clutch_loss_W="not modeled (0)")


def dead_time(m):
    dev = dict(e1.DEVICES[GAN], t_dead=100e-9)
    si20 = battery(m, e1.DEVICES[SI], 20e3)["p_batt"]
    out = {}
    for fsw in (20e3, 40e3):
        b15, b100 = battery(m, e1.DEVICES[GAN], fsw), battery(m, dev, fsw)
        out[f"{fsw / 1e3:.0f} kHz"] = dict(p_inv_15ns=b15["p_inv"], p_inv_100ns=b100["p_inv"],
                                           p_batt_15ns=b15["p_batt"], p_batt_100ns=b100["p_batt"],
                                           saving_vs_Si20_15ns_pct=100 * (1 - b15["p_batt"] / si20),
                                           saving_vs_Si20_100ns_pct=100 * (1 - b100["p_batt"] / si20))
    return out


# ----------------------------------------------------------------------------- A4c
K_DEG = K_CABLE * R_PULLEY * np.pi / 180      # N of cable force per degree of pulley angle (rigid routing)


class PIForceController(KneeExoController):
    """Wu's trigger and phase estimate (Eqs. 1-2), but a continuous PI loop on cable force at 200 Hz:
    reference = Wu's key-point force profile, position = taut point + (F_ref + Kp e + integral) / k."""
    KP, KI, DT = 0.5, 10.0, 1 / 200          # crossover ~1.8 Hz on the normalized loop

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.I = 0.0

    def step(self, t, theta, F):
        _, p, trig = super().step(t, theta, F)   # its position profile is not used
        if not 0 <= p < 60:
            self.I = 0.0
            return self.P0, p, trig
        f_ref = float(np.interp(p, [0, *self.p_key, 60], [0, *self.F_tgt, 0]))
        e = f_ref - F
        self.I = float(np.clip(self.I + self.KI * e * self.DT, -80, 80))
        return float(x_free(theta) + (f_ref + self.KP * e + self.I) / K_DEG), p, trig


def pi_job(spec):
    case, seed = spec
    kw = dict(ctrl_factory=PIForceController)
    if case != "Ideal":
        kw["adc"] = adc(case, seed)
    s, o = run(seed=seed, **kw)
    o.pop("F_keys", None)
    return dict(o, case=case, seed=seed)


# ----------------------------------------------------------------------------- A4d
def knee_rate_log(seed=1):
    """True knee rate (deg/s) and kick phase (%) of the right leg at the 200 Hz control rate, assist on, 20-120 s."""
    s = ProbeSim(seed=seed)
    s.reset(overrides=OVERRIDES)
    leg, out = s.legs["R"], []
    for i in range(int(120 / s.dt)):
        s.step()
        if i % s.n_ctrl == 0 and i * s.dt > 20:
            out.append((np.degrees(s.d.qvel[leg.v_knee]), leg.kick.phase * 100))
    return np.array(out)


def kicks(phase):
    return np.concatenate([[0], np.cumsum(np.diff(phase) < -50)])


def detect(rate, phase, thr, fc=20.0, dt=1 / 200):
    """First upward crossing of `thr` by the 20 Hz low-passed rate in each whole kick: (time s, crossings)."""
    a = dt / (dt + 1 / (2 * np.pi * fc))
    y = np.empty_like(rate)
    acc = rate[0]
    for i, x in enumerate(rate):
        acc += a * (x - acc)
        y[i] = acc
    k_id, ev = kicks(phase), {}
    for k in np.unique(k_id)[1:-1]:
        idx = np.where(k_id == k)[0]
        up = idx[1:][(y[idx[1:]] >= thr) & (y[idx[:-1]] < thr)]
        if len(up):                                     # crossing time interpolated between the two samples
            i = up[0]
            ev[int(k)] = ((i - 1 + (thr - y[i - 1]) / (y[i] - y[i - 1])) * dt, len(up))
        else:
            ev[int(k)] = (None, 0)
    return ev


def fast_trigger(log, seed=0):
    rate, phase = log[:, 0], log[:, 1]
    r = np.sign(np.mean(rate[(phase > 5) & (phase < 40)])) * rate      # extension during the strike is positive
    k_id = kicks(phase)
    peaks = [r[k_id == k].max() for k in np.unique(k_id)[1:-1]]
    thr = 0.5 * float(np.median(peaks))
    true = detect(r, phase, thr)
    noise = np.random.default_rng(seed).standard_normal(len(r))
    cases = {n: v["gyro_nd"] for n, v in IMUS.items()}
    cases.update({f"sweep {nd:g} deg/s/rtHz": nd for nd in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0)})
    out = {}
    for name, nd in cases.items():
        sg = nd * np.sqrt(100.0) * np.sqrt(2)          # two IMUs (thigh - shank), 100 Hz bandwidth, deg/s per sample
        meas = detect(r + sg * noise, phase, thr)
        err, missed, extra = [], 0, 0
        for k, (tt, _) in true.items():
            tm, n = meas.get(k, (None, 0))
            if tt is None:
                continue
            if tm is None:
                missed += 1
            else:
                err.append(tm - tt)
                extra += max(0, n - 1)
        rms = float(np.sqrt(np.mean(np.square(err)))) if err else None
        out[name] = dict(gyro_nd=nd, n_kicks=len(err) + missed, missed=missed, extra_crossings=extra,
                         timing_err_rms_ms=None if rms is None else 1e3 * rms,
                         timing_err_rms_pct_kick=None if rms is None else 100 * rms / CYCLE_S)
    return dict(threshold_deg_s=thr, peak_rate_median_deg_s=float(np.median(peaks)), cases=out)


# ----------------------------------------------------------------------------- A4e
def mission_log(drag):
    s, _ = run(log=True, water=(drag, 0.65))
    a = np.array(s.log)
    a = a[a[:, 0] >= a[-1, 0] - 20 * 2.3]
    return dict(t=a[:, 0], tau=a[:, 1], qd=a[:, 2])


def sensitivity(missions):
    rows = []
    for drag, m in missions.items():
        for qrr in (0.0, 122e-9, 244e-9):
            for h in (100.0, 500.0, 1000.0):
                env, si = (27.0, h), dict(e1.DEVICES[SI], qrr=qrr)
                si20, si40 = battery(m, si, 20e3, env), battery(m, si, 40e3, env)
                g20, g40 = battery(m, e1.DEVICES[GAN], 20e3, env), battery(m, e1.DEVICES[GAN], 40e3, env)
                rows.append(dict(drag=drag, qrr_nC=qrr * 1e9, h=h, p_batt_Si20=si20["p_batt"],
                                 p_batt_GaN40=g40["p_batt"],
                                 saving_equal_20k_pct=100 * (1 - g20["p_batt"] / si20["p_batt"]),
                                 saving_GaN40_vs_Si20_pct=100 * (1 - g40["p_batt"] / si20["p_batt"]),
                                 inv_ratio_40k=si40["p_inv"] / g40["p_inv"], tj_max_Si40=si40["tj_max"]))
    effects = {}
    for metric in ("p_batt_Si20", "saving_equal_20k_pct", "saving_GaN40_vs_Si20_pct", "inv_ratio_40k", "tj_max_Si40"):
        v = [r[metric] for r in rows]
        effects[metric] = dict(min=min(v), max=max(v), **{
            f"main_effect_{f}": float(np.ptp([np.mean([r[metric] for r in rows if r[f] == lv])
                                              for lv in sorted({r[f] for r in rows})]))
            for f in ("drag", "qrr_nC", "h")})
    return dict(rows=rows, effects=effects)


def main():
    log = []

    def say(s):
        print(s, flush=True)
        log.append(s)

    res = {}
    with Pool(int(os.environ.get("E5_WORKERS", "4")), maxtasksperchild=4) as pool:   # ~1.5 GB per worker
        a2 = pool.map_async(knee_power, [(d, a, s) for d, a in ((1.0, 1.0), (1.0, 0.65)) for s in SEEDS])
        pi = pool.map_async(pi_job, [(c, s) for c in ("Ideal",) + tuple(ADCS) for s in SEEDS])
        rate = pool.apply_async(knee_rate_log)
        mis = pool.map_async(mission_log, [0.121, 0.442, 1.0])
        a2, pi, rate, mis = a2.get(), pi.get(), rate.get(), mis.get()

    res["A2"] = dict(rows=a2, summary={f"drag x{d}, added x{a}": ci95([r["knee_power_W"] for r in a2
                                                                     if r["drag"] == d and r["added"] == a])
                                       for d, a in ((1.0, 1.0), (1.0, 0.65))})
    for k, v in res["A2"]["summary"].items():
        say(f"A2 knee power {k}: {v['mean']:.2f} ± {v['ci']:.2f} W (n={v['n']})")

    m = e1.mission()
    res["A4a"] = power_flow(m)
    for k, r in res["A4a"]["rows"].items():
        say(f"A4a {k}: mech {r['p_mech']:.2f} + Cu {r['p_cu']:.2f} + ripple {r['p_ripple']:.2f} + inverter "
            f"{r['p_inv']:.2f} + electronics {r['p_idle']:.2f} = {r['p_batt']:.2f} W")
    say(f"A4a braking power discarded (no regeneration): {res['A4a']['braking_power_discarded_W']:.2f} W; "
        "gearbox/clutch loss not modeled")

    res["A4b"] = dead_time(m)
    for k, r in res["A4b"].items():
        say(f"A4b GaN {k}: inverter {r['p_inv_15ns']:.3f} W (15 ns) -> {r['p_inv_100ns']:.3f} W (100 ns); battery "
            f"{r['p_batt_15ns']:.2f} -> {r['p_batt_100ns']:.2f} W; saving vs Si 20 kHz "
            f"{r['saving_vs_Si20_15ns_pct']:.2f} -> {r['saving_vs_Si20_100ns_pct']:.2f} %")

    base = {r["seed"]: r for r in pi if r["case"] == "Ideal"}
    res["A4c"] = dict(gains=dict(Kp=PIForceController.KP, Ki=PIForceController.KI, k_N_per_deg=K_DEG), rows=pi,
                      summary={})
    for c in ("Ideal",) + tuple(ADCS):
        rs = [r for r in pi if r["case"] == c]
        item = {k: ci95([r[k] for r in rs]) for k in ("cable_peak", "cable_err_rms", "exo_peak", "energy_Wh_per_min")}
        if c != "Ideal":
            item["diff_cable_peak"] = ci95([r["cable_peak"] - base[r["seed"]]["cable_peak"] for r in rs])
        res["A4c"]["summary"][c] = item
        say(f"A4c PI {c:38s} cable peak {item['cable_peak']['mean']:7.1f} ± {item['cable_peak']['ci']:.1f} N  "
            f"rms err {item['cable_err_rms']['mean']:6.1f} N" +
            (f"  diff {item['diff_cable_peak']['mean']:+.1f} ± {item['diff_cable_peak']['ci']:.1f} N" if c != "Ideal" else ""))

    res["A4d"] = fast_trigger(rate)
    say(f"A4d threshold {res['A4d']['threshold_deg_s']:.1f} deg/s (median peak {res['A4d']['peak_rate_median_deg_s']:.1f})")
    for k, r in res["A4d"]["cases"].items():
        rms = "none detected" if r["timing_err_rms_ms"] is None else \
            f"rms {r['timing_err_rms_ms']:.3f} ms ({r['timing_err_rms_pct_kick']:.4f} % kick)"
        say(f"A4d {k:40s} nd {r['gyro_nd']:<7g} {rms}  missed {r['missed']}/{r['n_kicks']}  extra {r['extra_crossings']}")

    res["A4e"] = sensitivity(dict(zip((0.121, 0.442, 1.0), mis)))
    for k, e in res["A4e"]["effects"].items():
        say(f"A4e {k:26s} range {e['min']:.3f}-{e['max']:.3f}  main effects: drag {e['main_effect_drag']:.3f}, "
            f"Qrr {e['main_effect_qrr_nC']:.3f}, h {e['main_effect_h']:.3f}")

    json.dump(res, open(os.path.join(OUT, "e10_editor_tasks.json"), "w"), indent=1, default=float)
    open(os.path.join(OUT, "e10_log.txt"), "w").write("\n".join(log) + "\n")


if __name__ == "__main__":
    main()
