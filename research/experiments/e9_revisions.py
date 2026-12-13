"""
E9: revisions asked for by the manuscript review (M3 water load, M5 Eq. (3), extra seeds).

1. Water-load retune. Net knee-servo power over a kick cycle equals the knee's hydrodynamic dissipation (prescribed
   periodic kinematics, no exo). Added mass is set to Ca = 0.65 (SWUM, Nakashima 2007) and the drag scale is solved so
   that one knee dissipates
     - 19.0 W: both knees together use the diver's whole 38 W mechanical budget (Pendergast 2003, 0.88 kJ/m at the
       0.457 m/s of Wu et al.). The largest load the power balance allows -> the new nominal case.
     - 9.5 W:  the knees use half of that budget (assumed share) -> the low case.
2. Extra seeds: the key E1/E2 cases at the calibrated loads, seeds 1-10.
3. Eq. (3) out of sample: k is fitted on E5's seeds 1-5 at 8/10/12 bits (as in E7), then tested on new seeds 6-10
   at 8-14 bits, including 9 and 11 bits, which were never used for fitting. Original water load, as in E5.

    python e9_revisions.py      (~10 min on 12 workers)  ->  results/e9_revisions.json, results/e9_log.txt
"""
import json
import os
from multiprocessing import Pool

import numpy as np

from e5_robustness import ci95, job
from e6_reduced_models import quant_chatter
from exo_params import GEAR_RATIO, J_ROTOR, POS_BW_HZ
from exp_common import OUT, ProbeSim

ADDED = 0.65
DRAG_GRID = [0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0]
TARGETS_W = {"balance-closed (nominal)": 19.0, "half budget (low)": 9.5}
SEEDS = list(range(1, 11))
E2_CASES = ("HX711 @ 10 SPS", "HX711 @ 80 SPS", "NAU7802 @ 320 SPS", "ADS1220 @ 1000 SPS")
FIT_BITS, TEST_BITS, TEST_SEEDS = (8, 10, 12), (8, 9, 10, 11, 12, 14), [6, 7, 8, 9, 10]


def knee_power(spec):
    """Net knee-servo power (W, right leg), no exo, after a 10 s settle."""
    drag, seed = spec
    s = ProbeSim(seed=seed, water=(drag, ADDED))
    s.reset(overrides={"SET_mode_0noexo_1off_2on": 0, "SET_kinematics_0paper_1fixed": 1.0})
    leg, p = s.legs["R"], []
    for i in range(int(70 / s.dt)):
        s.step()
        if i * s.dt > 10:
            p.append(s.d.ctrl[leg.a_knee] * s.d.qvel[leg.v_knee])
    return drag, seed, float(np.mean(p))


def solve_drag(grid, target):
    """Drag scale giving `target` W, by linear interpolation of the (monotonic) power curve."""
    d, p = zip(*sorted(grid.items()))
    assert all(np.diff(p) > 0), "knee power must rise with drag"
    assert p[0] <= target <= p[-1], f"target {target} W outside the grid {p[0]:.1f}-{p[-1]:.1f} W"
    return float(np.interp(target, p, d))


def eq3_fit(rows, seeds, bits):
    """Closed-loop chatter (quadrature over 24 bits) and the open-loop law, per resolution, over the given seeds."""
    ref = {r["seed"]: r["torque_chatter_Nm"] for r in rows if r["case"] == "24-bit" and r["seed"] in seeds}
    out = {}
    for b in bits:
        q = [np.sqrt(max(0.0, r["torque_chatter_Nm"] ** 2 - ref[r["seed"]] ** 2))
             for r in rows if r["case"] == f"{b}-bit" and r["seed"] in ref]
        out[b] = dict(closed_loop_Nm=float(np.mean(q)), law_Nm=float(quant_chatter(b, GEAR_RATIO, J_ROTOR, POS_BW_HZ)[0]),
                      n=len(q), per_seed=[float(x) for x in q])
    return out


def main():
    log = []

    def say(s):
        print(s, flush=True)
        log.append(s)

    with Pool(int(os.environ.get("E5_WORKERS", "4")), maxtasksperchild=4) as pool:   # ~1.5 GB per worker
        # 1. calibration curve (3 seeds per drag scale)
        pw = pool.map(knee_power, [(d, s) for d in DRAG_GRID for s in (1, 2, 3)])
        grid = {d: float(np.mean([p for dd, _, p in pw if dd == d])) for d in DRAG_GRID}
        say("knee power vs drag scale (added mass x0.65, 3 seeds): " +
            ", ".join(f"x{d}: {p:.1f} W" for d, p in grid.items()))
        loads = {name: solve_drag(grid, w) for name, w in TARGETS_W.items()}
        for name, d in loads.items():
            say(f"  {name}: {TARGETS_W[name]} W per knee -> drag x{d:.3f}, added mass x{ADDED}")

        # 2 + 3. closed-loop runs
        specs = []
        for name, d in loads.items():
            w = (d, ADDED)
            for s in SEEDS:
                specs.append((name, "no exo", s, dict(mode=0, water=w)))
                specs.append((name, "Ideal", s, dict(water=w, e1=True)))
                for a in E2_CASES:
                    specs.append((name, a, s, dict(water=w, probe="adc", adc_name=a)))
        for s in TEST_SEEDS:
            for b in (24,) + TEST_BITS:
                specs.append(("E4", f"{b}-bit", s, dict(enc_bits=b, chatter=True)))
        for s in (1, 2, 3, 4, 5):                   # 9 and 11 bits on the fit seeds too, for a complete table
            for b in (9, 11):
                specs.append(("E4", f"{b}-bit", s, dict(enc_bits=b, chatter=True)))
        say(f"{len(specs)} closed-loop runs")
        rows = []
        for i, r in enumerate(pool.imap_unordered(job, specs), 1):
            rows.append(r)
            if i % 20 == 0:
                print(f"  {i}/{len(specs)}", flush=True)

    summ = []
    for name in loads:
        base = {r["seed"]: r for r in rows if r["group"] == name and r["case"] == "Ideal"}
        ne = {r["seed"]: r for r in rows if r["group"] == name and r["case"] == "no exo"}
        for case in ("no exo", "Ideal") + E2_CASES:
            rs = [r for r in rows if r["group"] == name and r["case"] == case]
            item = dict(load=name, case=case, n=len(rs))
            for k in ("cable_peak", "cable_err_rms", "muscle_peak", "muscle_avg", "i_peak", "p_mech", "p_cu",
                      "p_inv_EPC2218", "p_inv_Infineon", "p_batt_EPC2218", "p_batt_Infineon"):
                if any(r.get(k) is not None for r in rs):
                    item[k] = ci95([r.get(k) for r in rs])
            if case in E2_CASES:
                item["diff_cable_peak"] = ci95([r["cable_peak"] - base[r["seed"]]["cable_peak"] for r in rs])
            if case == "Ideal":
                item["peak_change_pct"] = ci95([100 * (r["muscle_peak"] / ne[r["seed"]]["muscle_peak"] - 1) for r in rs])
                item["avg_change_pct"] = ci95([100 * (r["muscle_avg"] / ne[r["seed"]]["muscle_avg"] - 1) for r in rs])
                item["gan_saving_pct"] = ci95([100 * (1 - r["p_batt_EPC2218"] / r["p_batt_Infineon"]) for r in rs])
            summ.append(item)

    e5 = json.load(open(os.path.join(OUT, "e5_robustness.json")))["rows"]
    e4 = [r for r in e5 if r["group"] == "E4"] + [r for r in rows if r["group"] == "E4"]
    fit = eq3_fit(e4, {1, 2, 3, 4, 5}, FIT_BITS)
    k = float(np.mean([v["closed_loop_Nm"] / v["law_Nm"] for v in fit.values()]))
    test = eq3_fit(e4, set(TEST_SEEDS), TEST_BITS)
    for b, v in test.items():
        v["predicted_Nm"] = k * v["law_Nm"]
        v["error_pct"] = 100 * (v["predicted_Nm"] / v["closed_loop_Nm"] - 1)
        v["held_out"] = "seed" if b in FIT_BITS else "seed and resolution"
    eq3 = dict(k_fit=k, fit_bits=list(FIT_BITS), fit_seeds=[1, 2, 3, 4, 5], test_seeds=TEST_SEEDS, test=test,
               mae_pct_8_12=float(np.mean([abs(test[b]["error_pct"]) for b in (8, 9, 10, 11, 12)])))

    res = dict(calibration=dict(added_mass_scale=ADDED, targets_W=TARGETS_W, power_vs_drag=grid, drag_scale=loads),
               summary=summ, eq3=eq3, rows=rows)
    json.dump(res, open(os.path.join(OUT, "e9_revisions.json"), "w"), indent=1, default=float)

    for s in summ:
        txt = "  ".join(f"{k} {s[k]['mean']:.2f}±{(s[k]['ci'] or 0):.2f}" for k in
                        ("cable_peak", "diff_cable_peak", "muscle_peak", "peak_change_pct", "avg_change_pct", "i_peak",
                         "p_batt_EPC2218", "p_batt_Infineon", "gan_saving_pct") if k in s)
        say(f"{s['load'][:24]:24s} {s['case']:22s} n={s['n']}  {txt}")
    say(f"Eq. (3): k fitted on seeds 1-5, 8/10/12 bits = {k:.3f}")
    for b, v in test.items():
        say(f"  {b:2d} bits, seeds 6-10 ({v['held_out']} held out): closed loop {v['closed_loop_Nm']:.4f} N*m, "
            f"predicted {v['predicted_Nm']:.4f}, error {v['error_pct']:+.1f} %")
    say(f"  mean |error| 8-12 bits: {eq3['mae_pct_8_12']:.1f} %")
    open(os.path.join(OUT, "e9_log.txt"), "w").write("\n".join(log) + "\n")


if __name__ == "__main__":
    main()
