"""
E5: robustness of the E1-E4 conclusions.

1. Seeds: the key E2, E3 and E4 cases are rerun with 5 random seeds (kick sequence, sensor noise), giving the
   mean, 95 % confidence interval and the paired difference against each experiment's reference.
2. Water load: the leg/fin drag coefficients (x1, x0.75, x0.5) and added mass (x1, x0.65) are scaled together
   (3 seeds each), because the power-balance check suggests Sim D's water load is ~2x too high. For each
   combination: the knee demand with no exo, the offload with the exo, the HX711 @ 10 SPS overshoot and the
   E1 inverter numbers (EPC2218 @ 40 kHz, BSC035N10NS5 @ 20 kHz).
3. Diagnostic: E4's 60 s runs averaged kicks from before the force iteration settles; E4 is rerun at 120 s,
   and a 60 s run without encoder quantisation shows how much of E4's lower force came from run length.

    python e5_robustness.py      (~8 min on 12 workers)  ->  results/e5_robustness.json
"""
import json
import os
from multiprocessing import Pool

import numpy as np
from scipy import stats

from e1_power_stage import DEVICES, ENVIRONMENTS, P_IDLE, electrical, simulate
from e2_loadcell_adc import ADCS, CAP_N, COLD_ZERO_SHIFT_N, UV_PER_N
from e3_imu_trigger import IMUS, SOFT_TISSUE_DEG
from e4_encoder import chatter
from exp_common import OUT, ImuPair, SincADC, run

SEEDS = [1, 2, 3, 4, 5]
WATER_SEEDS = [1, 2, 3]
WATER = [(1.0, 1.0), (0.75, 1.0), (0.5, 1.0), (1.0, 0.65), (0.75, 0.65), (0.5, 0.65)]
E1_POINTS = [("GaN: EPC2218 (100 V eGaN)", 40e3), ("Si: Infineon BSC035N10NS5 (100 V OptiMOS 5)", 20e3)]


def adc(name, seed, offset=0.0):
    odr, order, nv = ADCS[name]
    return SincADC(odr, order, noise_N=nv * 1e-3 / UV_PER_N, lsb_N=CAP_N / 2 ** 23, offset_N=offset, seed=seed)


def e1_metrics(log):
    """E1 numbers from one run's motor log (last ~20 kicks), pool water."""
    a = np.array(log)
    a = a[a[:, 0] >= a[-1, 0] - 20 * 2.3]
    m = dict(t=a[:, 0], tau=a[:, 1], qd=a[:, 2])
    el = electrical(m)
    out = dict(i_peak=float(el["i"].max()), p_mech=float(np.mean(np.maximum(el["p_mech"], 0))),
               p_cu=float(np.mean(el["p_cu"])))
    for name, fsw in E1_POINTS:
        r = simulate(DEVICES[name], fsw, el, m["t"], ENVIRONMENTS["pool water 27 C, 0.46 m/s"])
        tag = name.split(":")[1].split()[0]
        out[f"p_inv_{tag}"] = r["p_inv_avg"]
        out[f"p_batt_{tag}"] = out["p_mech"] + out["p_cu"] + r["p_ripple"] + r["p_inv_avg"] + P_IDLE
    return out


def job(spec):
    group, case, seed, kw = spec
    kw = dict(kw)
    probe = kw.pop("probe", None)
    if probe == "adc":
        kw["adc"] = adc(kw.pop("adc_name"), seed, kw.pop("offset", 0.0))
    elif probe == "imu":
        kw["imu"] = ImuPair(**IMUS[kw.pop("imu_name")], tau=kw.pop("tau"), slow_err_deg=kw.pop("slow", 0.0), seed=seed)
    want_e1 = kw.pop("e1", False)
    want_chatter = kw.pop("chatter", False)
    s, o = run(seed=seed, log=want_e1 or want_chatter, **kw)
    o.pop("F_keys", None)
    if want_chatter:
        o["torque_chatter_Nm"] = chatter(s.log)
    if want_e1:
        o.update(e1_metrics(s.log))
    o.update(group=group, case=case, seed=seed)
    return o


def specs():
    out = []
    for seed in SEEDS:
        out.append(("E2", "Ideal", seed, dict()))
        for name in ("HX711 @ 10 SPS", "HX711 @ 80 SPS", "NAU7802 @ 320 SPS", "ADS1220 @ 1000 SPS"):
            out.append(("E2", name, seed, dict(probe="adc", adc_name=name)))
        out.append(("E2", "ADS1220 @ 1000 SPS + cold zero shift", seed,
                    dict(probe="adc", adc_name="ADS1220 @ 1000 SPS", offset=COLD_ZERO_SHIFT_N)))
        out.append(("E3", "Sim D default", seed, dict()))
        for imu, tau, slow, case in (("TDK ICM-42688-P", 0.5, 0.0, "ICM-42688-P tau 0.5 s"),
                                     ("TDK MPU-6050 (legacy hobby part)", 0.5, 0.0, "MPU-6050 tau 0.5 s"),
                                     ("TDK ICM-42688-P", 2.0, 0.0, "ICM-42688-P tau 2 s"),
                                     ("TDK ICM-42688-P", 0.5, SOFT_TISSUE_DEG, "ICM-42688-P tau 0.5 s + soft tissue")):
            out.append(("E3", case, seed, dict(probe="imu", imu_name=imu, tau=tau, slow=slow)))
        for bits in (24, 14, 12, 10, 8):
            out.append(("E4", f"{bits}-bit", seed, dict(enc_bits=bits, chatter=True)))
        out.append(("E4diag", "no quantisation, 60 s", seed, dict(seconds=60.0)))
        out.append(("E4diag", "24-bit, 60 s", seed, dict(seconds=60.0, enc_bits=24)))
    for seed in WATER_SEEDS:
        for drag, added in WATER:
            w = f"drag x{drag}, added mass x{added}"
            out.append(("water", w + " | no exo", seed, dict(mode=0, water=(drag, added))))
            out.append(("water", w + " | assist, ideal", seed, dict(water=(drag, added), e1=True)))
            out.append(("water", w + " | assist, HX711 @ 10 SPS", seed,
                        dict(water=(drag, added), probe="adc", adc_name="HX711 @ 10 SPS")))
    return out


def ci95(x):
    x = np.asarray([v for v in x if v is not None], float)
    if len(x) < 2:
        return dict(mean=float(x.mean()) if len(x) else None, ci=None, sd=None, n=len(x))
    h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return dict(mean=float(x.mean()), ci=float(h), sd=float(x.std(ddof=1)), n=len(x))


METRICS = ["cable_peak", "cable_err_rms", "exo_peak", "muscle_peak", "muscle_avg", "motor_peak",
           "trig_phase_median", "trig_phase_sd", "missed", "doubles", "knee_err_rms", "energy_Wh_per_min",
           "torque_chatter_Nm", "i_peak", "p_inv_EPC2218", "p_inv_Infineon", "p_batt_EPC2218", "p_batt_Infineon"]
REFS = {"E2": "Ideal", "E3": "ICM-42688-P tau 0.5 s", "E4": "24-bit"}


def summarise(rows):
    summ = {}
    for r in rows:
        summ.setdefault((r["group"], r["case"]), []).append(r)
    out = []
    for (g, c), rs in summ.items():
        item = dict(group=g, case=c)
        for k in METRICS:
            if any(k in r and r[k] is not None for r in rs):
                item[k] = ci95([r.get(k) for r in rs])
        ref = REFS.get(g)
        if ref and c != ref:       # paired difference against the experiment's reference, same seeds
            base = {r["seed"]: r for r in rows if r["group"] == g and r["case"] == ref}
            for k in ("cable_peak", "exo_peak", "trig_phase_sd", "torque_chatter_Nm", "energy_Wh_per_min"):
                d = [r[k] - base[r["seed"]][k] for r in rs if r.get(k) is not None and r["seed"] in base]
                if d:
                    item["diff_" + k] = ci95(d)
        out.append(item)
    # offload vs no exo at the same water load and seed
    for drag, added in WATER:
        w = f"drag x{drag}, added mass x{added}"
        ne = {r["seed"]: r for r in rows if r["case"] == w + " | no exo"}
        on = {r["seed"]: r for r in rows if r["case"] == w + " | assist, ideal"}
        red_pk = [100 * (on[s]["muscle_peak"] / ne[s]["muscle_peak"] - 1) for s in on if s in ne]
        red_avg = [100 * (on[s]["muscle_avg"] / ne[s]["muscle_avg"] - 1) for s in on if s in ne]
        out.append(dict(group="water_offload", case=w, peak_change_pct=ci95(red_pk), avg_change_pct=ci95(red_avg)))
    return out


def main():
    jobs = specs()
    print(f"{len(jobs)} runs")
    with Pool(int(os.environ.get("E5_WORKERS", "10"))) as p:
        rows = []
        for i, r in enumerate(p.imap_unordered(job, jobs), 1):
            rows.append(r)
            if i % 10 == 0:
                print(f"  {i}/{len(jobs)} done", flush=True)
    summary = summarise(rows)
    json.dump(dict(rows=rows, summary=summary), open(os.path.join(OUT, "e5_robustness.json"), "w"), indent=1,
              default=float)
    for s in summary:
        keys = [k for k in ("cable_peak", "diff_cable_peak", "exo_peak", "trig_phase_sd", "torque_chatter_Nm",
                            "diff_torque_chatter_Nm", "i_peak", "p_batt_EPC2218", "p_batt_Infineon",
                            "peak_change_pct", "avg_change_pct") if k in s]
        txt = "  ".join(f"{k} {s[k]['mean']:.3f}±{(s[k]['ci'] or 0):.3f}" for k in keys if s[k]["mean"] is not None)
        print(f"{s['group']:13s} {s['case'][:58]:58s} {txt}")


if __name__ == "__main__":
    main()
