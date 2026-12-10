"""
Headless validation + mini study for the MuJoCo exoskeleton model. Writes results_mujoco/.

    python check_sim.py          (~1-2 min)
"""
import json
import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from exo_params import BODY_MASS, TAU_PEAK, TORQUE_PAPER
from exo_sim import ExoSim
from run_bench import PAPER_ARM, sweep_headless

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_mujoco")
os.makedirs(OUT, exist_ok=True)
SIM_S = 50.0          # ~22 kicks per run (the force iteration needs ~12); the last 6 are averaged


def run(mode, kin_fixed=False, F_pk=160.0, shift=0.0, seconds=SIM_S, seed=1):
    s = ExoSim("diver", seed=seed)
    s.reset(overrides={"SET_mode_0noexo_1off_2on": mode, "SET_kinematics_0paper_1fixed": 1.0 if kin_fixed else 0.0,
                       "SET_Fpk_target_N": F_pk, "SET_assist_onset_shift_pct": shift})
    ratio = []
    peak_motor = 0.0
    for i in range(int(seconds / s.dt)):
        s.step()
        if i % 50 == 0:
            leg = s.legs["R"]
            qc = s.d.qpos[leg.q_car]
            qr = s.d.qpos[s.m.joint("rotor_R").qposadr[0]]
            if abs(qc) > 0.5:
                ratio.append(qr / qc)
        peak_motor = max(peak_motor, abs(s.legs["R"].tau_motor), abs(s.legs["L"].tau_motor))
    leg = s.legs["R"]
    st = s.stats("R", n=6)
    c = s.cond()
    out = dict(mode=mode, kin_fixed=kin_fixed, F_pk=F_pk, shift=shift, stats=st.get(c, {}),
               trigger_median=float(np.median(leg.trigger_phases[2:])) if len(leg.trigger_phases) > 2 else None,
               trigger_sd=float(np.std(leg.trigger_phases[2:])) if len(leg.trigger_phases) > 2 else None,
               F_keys=[float(x) for x in leg.ctrl.F_at_keys], gear_ratio=float(np.median(ratio)) if ratio else None,
               peak_motor_abs=peak_motor, energy_Wh_per_min=(leg.energy_J / 3600) / (seconds / 60),
               curves={k: v.tolist() for k, v in leg.last.get(c, {}).items()})
    return out


def pct(a, b):
    return 100.0 * (a / b - 1.0)


def main():
    t0 = time.time()
    checks = []

    def check(name, ok, detail):
        checks.append((name, bool(ok), detail))
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")

    fit = sweep_headless()
    arms = np.array(list(fit.values()))
    check("Moment arm 10-70 deg (bench rig)", np.all(np.abs(arms - PAPER_ARM) < 3.0),
          f"{arms.mean():.2f} mm (range {arms.min():.2f}-{arms.max():.2f}); paper 99.01 +/- 2.99")

    runs = {}
    for key, kw in (("no_exo", dict(mode=0)), ("assist_off", dict(mode=1)), ("assist_on", dict(mode=2)),
                    ("no_exo_fixedkin", dict(mode=0, kin_fixed=True)), ("assist_on_fixedkin", dict(mode=2, kin_fixed=True)),
                    ("on_80N_fixedkin", dict(mode=2, kin_fixed=True, F_pk=80)),
                    ("on_240N_fixedkin", dict(mode=2, kin_fixed=True, F_pk=240)),
                    ("on_shift-5_fixedkin", dict(mode=2, kin_fixed=True, shift=-5)),
                    ("on_shift-10_fixedkin", dict(mode=2, kin_fixed=True, shift=-10))):
        runs[key] = run(**kw)
        st = runs[key]["stats"]
        print(f"  {key:22s} muscle peak {st.get('muscle_peak_strike', np.nan):6.1f}  avg {st.get('muscle_avg', np.nan):5.1f}"
              f"  exo peak {st.get('exo_peak', np.nan):5.3f} @ {st.get('exo_peak_phase', np.nan):4.0f}%"
              f"  cable {st.get('cable_peak', np.nan):5.0f} N  motor {runs[key]['peak_motor_abs']:5.1f} N*m")

    on = runs["assist_on"]
    st = on["stats"]
    check("Gear ratio (rotor / disc)", abs(on["gear_ratio"] - 6.0) < 0.05, f"{on['gear_ratio']:.3f} (6:1 planetary)")
    check("Peak assist torque 0.18-0.22 N*m/kg", 0.18 <= st["exo_peak"] <= 0.22, f"{st['exo_peak']:.3f} N*m/kg (paper ~0.205)")
    check("Torque peak timing 15-22 % of kick", 15 <= st["exo_peak_phase"] <= 22, f"{st['exo_peak_phase']:.0f} % (paper ~18 %)")
    check("PD trigger ~88-91 % of kick", 88 <= on["trigger_median"] <= 91,
          f"{on['trigger_median']:.1f} % (SD {on['trigger_sd']:.2f}); paper ~90 %")
    check("Motor torque in the assist window <= 16 N*m", st["motor_peak"] <= TAU_PEAK,
          f"{st['motor_peak']:.1f} N*m kick-averaged peak (rated 8, peak 16; Sim A 12.0). "
          f"The 5 %-cycle return stroke saturates at {on['peak_motor_abs']:.0f} N*m")
    check("Passive modes stay below rated torque", runs["assist_off"]["peak_motor_abs"] < 8.0,
          f"assist off: {runs['assist_off']['peak_motor_abs']:.2f} N*m")
    check("Peak cable force near F_pk", 140 <= st["cable_peak"] <= 230, f"{st['cable_peak']:.0f} N (target 160; Sim A peak 221)")

    ne, nf, of = runs["no_exo"]["stats"], runs["no_exo_fixedkin"]["stats"], runs["assist_off"]["stats"]
    af = runs["assist_on_fixedkin"]["stats"]
    summary = {
        "assist_on_vs_no_exo_paper_kin": dict(peak=pct(st["muscle_peak_strike"], ne["muscle_peak_strike"]),
                                              avg=pct(st["muscle_avg"], ne["muscle_avg"])),
        "assist_off_vs_no_exo_paper_kin": dict(peak=pct(of["muscle_peak_strike"], ne["muscle_peak_strike"]),
                                               avg=pct(of["muscle_avg"], ne["muscle_avg"])),
        "assist_on_vs_no_exo_same_kin": dict(peak=pct(af["muscle_peak_strike"], nf["muscle_peak_strike"]),
                                             avg=pct(af["muscle_avg"], nf["muscle_avg"])),
    }
    for k in ("on_80N_fixedkin", "on_240N_fixedkin", "on_shift-5_fixedkin", "on_shift-10_fixedkin"):
        s2 = runs[k]["stats"]
        summary[k] = dict(peak=pct(s2["muscle_peak_strike"], nf["muscle_peak_strike"]),
                          avg=pct(s2["muscle_avg"], nf["muscle_avg"]), exo_peak=s2["exo_peak"])
    for k, v in summary.items():
        print(f"  {k:32s} " + "  ".join(f"{a} {b:+.1f}" for a, b in v.items()))

    json.dump(dict(checks=checks, runs=runs, summary=summary, bench_fit=fit),
              open(os.path.join(OUT, "results_mujoco.json"), "w"), indent=1)
    make_figure(runs)
    write_report(checks, runs, summary, fit)
    print(f"done in {time.time()-t0:.0f} s -> {OUT}")


def make_figure(runs):
    ph = np.arange(101)
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.2))
    ax[0].plot(ph, TORQUE_PAPER(ph), color="0.5", lw=2, label="paper Fig. 10b")
    ax[0].plot(ph, runs["assist_on"]["curves"]["exo"], color="#e2401b", lw=2, label="MuJoCo (last kick)")
    ax[0].set(xlabel="kick phase (%)", ylabel="exo knee torque (N·m/kg)", title="Assist torque")
    ax[0].legend()
    for k, col, lab in (("no_exo", "0.3", "no exo"), ("assist_off", "#5b8bd9", "assist off"),
                        ("assist_on", "#e2401b", "assist on")):
        ax[1].plot(ph, runs[k]["curves"]["muscle"], color=col, lw=2, label=lab)
    ax[1].axhline(0, color="k", lw=0.5)
    ax[1].set(xlabel="kick phase (%)", ylabel="knee muscle torque (N·m, + extensor)",
              title="Knee muscle torque (paper kinematics)")
    ax[1].legend()
    for k, col, lab in (("no_exo_fixedkin", "0.3", "no exo"), ("on_80N_fixedkin", "#f4a261", "80 N"),
                        ("assist_on_fixedkin", "#e2401b", "160 N"), ("on_240N_fixedkin", "#9b2226", "240 N")):
        ax[2].plot(ph, runs[k]["curves"]["muscle"], color=col, lw=2, label=lab)
    ax[2].axhline(0, color="k", lw=0.5)
    ax[2].set(xlabel="kick phase (%)", title="Same (assist-on) kinematics, F_pk sweep")
    ax[2].legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "mujoco_results.png"), dpi=130)


def write_report(checks, runs, summary, fit):
    on = runs["assist_on"]["stats"]
    L = ["# Simulation D: MuJoCo hardware simulation, results", "",
         "Generated by `check_sim.py`. Steady state = mean of the last 6 right-leg kicks of a 50 s run.", "",
         "## Checks", "", "| Check | Result | Value |", "|---|---|---|"]
    L += [f"| {n} | {'PASS' if ok else 'FAIL'} | {d} |" for n, ok, d in checks]
    L += ["", "## Steady state per run (right leg)", "",
          "| Run | Knee-extensor peak, strike (N·m) | Extensor avg (N·m) | Exo peak (N·m/kg) | Peak phase (%) | Cable peak (N) | Motor peak, assist (N·m) | Motor peak, abs (N·m) | Energy (Wh/min) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, r in runs.items():
        s = r["stats"]
        L.append(f"| {k} | {s.get('muscle_peak_strike', float('nan')):.1f} | {s.get('muscle_avg', float('nan')):.1f} | "
                 f"{s.get('exo_peak', float('nan')):.3f} | {s.get('exo_peak_phase', float('nan')):.0f} | "
                 f"{s.get('cable_peak', float('nan')):.0f} | {s.get('motor_peak', float('nan')):.1f} | "
                 f"{r['peak_motor_abs']:.1f} | {r['energy_Wh_per_min']:.2f} |")
    L += ["", "## Muscle-torque changes (%)", "", "| Comparison | Peak (strike) | Average | Exo peak |", "|---|---|---|---|"]
    for k, v in summary.items():
        ep = f"{v['exo_peak']:.3f}" if "exo_peak" in v else ("—" if "off" in k else f"{on['exo_peak']:.3f}")
        L.append(f"| {k} | {v['peak']:+.1f} | {v['avg']:+.1f} | {ep} |")
    L += ["", "Bench moment arm (mm): " + ", ".join(f"{a}°: {v:.2f}" for a, v in sorted(fit.items())),
          "", "![results](mujoco_results.png)", ""]
    open(os.path.join(OUT, "REPORT_mujoco.md"), "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    main()
