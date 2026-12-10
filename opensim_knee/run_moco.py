"""
OpenSim Moco simulations of the knee-extension exosuit module.

For each condition, Moco finds the muscle excitations that reproduce the paper's measured knee motion
(Fig. 10a) over one flutter-kick cycle with the least muscle effort. Periodic states are enforced and the
exo cable force is prescribed.
  no_exo      : leg only
  assist_off  : leg + exo parts, cable held by the 10 N spring pretension (clutch disengaged)
  assist_on   : leg + exo parts, cable force = paper Fig. 10b torque / 99.01 mm
  sweep       : assist_on kinematics, cable-force profile scaled to different peaks (threshold study)

Predicted activations are normalized as in the paper (muscle / no-exo peak; quadriceps = RF + VL + VM
renormalized to its no-exo peak) and compared with Table II. No EMG data are used as model input, so every
muscle number is a prediction from mechanics.

Run:  <opensim env python> run_moco.py      ->  results_opensim/
"""
import json
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import opensim as osim

import build_model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results_opensim")
os.makedirs(OUT, exist_ok=True)
D = json.load(open(os.path.join(HERE, "..", "model_data.json")))
PHI = np.array(D["phi"])
M, RK = D["M"], D["rk"]
F_PRE = 10.0
MESH = int(os.environ.get("MOCO_MESH", 50))

TABLE_II = {  # % change, mean +/- SEM (n = 5), * = p < 0.05
    "quad":     dict(on=(-20.9, 7.5, "*"), on_avg=(-7.5, 13.1, ""), off=(37.9, 23.2, ""), on_vs_off=(-38.5, 7.7, "*")),
    "rect_fem": dict(on=(-28.8, 7.6, "*"), on_avg=(-14.6, 13.6, ""), off=(22.8, 22.0, ""), on_vs_off=(-38.6, 7.0, "*")),
    "vas_lat":  dict(on=(-21.8, 13.4, ""), on_avg=(-7.0, 15.1, ""), off=(47.5, 27.6, ""), on_vs_off=(-40.8, 12.2, "*")),
    "vas_med":  dict(on=(-5.8, 10.6, ""), on_avg=(-2.0, 12.7, ""), off=(63.2, 32.4, ""), on_vs_off=(-36.8, 8.3, "*")),
    "hams":     dict(on=(7.1, 30.7, ""), on_avg=(0.9, 18.0, ""), off=(22.1, 30.5, ""), on_vs_off=(-10.2, 11.8, "")),
    "gas":      dict(on=(-20.9, 6.8, ""), on_avg=(-20.6, 5.3, "*"), off=(-7.8, 10.9, ""), on_vs_off=(-9.1, 12.2, "")),
}
MUSCLES = list(build_model.MUSCLES)


def curve(arr, phase):
    return np.interp(phase % 100, PHI, arr)


def write_reference(cond, T, fname):
    """Knee angle + speed reference (.sto) for one kick of condition `cond`."""
    ph = np.linspace(0, 100, 201)
    t = ph / 100 * T
    q = np.radians(curve(D["knee"][cond], ph))
    qd = np.gradient(q, t)
    table = osim.TimeSeriesTable()
    table.setColumnLabels(["/jointset/knee/knee_angle/value", "/jointset/knee/knee_angle/speed"])
    for ti, a, b in zip(t, q, qd):
        table.appendRow(float(ti), osim.RowVector([float(a), float(b)]))
    table.addTableMetaDataString("inDegrees", "no")
    osim.STOFileAdapter.write(table, fname)
    return t, q


def cable_profile(kind, F_pk=160.0, advance=0.0):
    """Exo cable force (N) vs phase: paper Fig. 10b torque converted with the 99.01 mm moment arm.

    advance > 0 shifts the whole profile earlier by that many % of the kick cycle.
    """
    if kind == "off":
        return np.full_like(PHI, F_PRE)
    F = np.array(D["torque_paper"]) * M / RK                  # peak ~165 N
    F = np.interp((PHI + advance) % 100, PHI, F)
    return F * (F_pk / 160.0)


def solve(cond, kin, cable=None, tag=None):
    tag = tag or cond
    T = D["cycleT"][kin]
    ref = os.path.join(OUT, f"ref_{kin}.sto")
    write_reference(kin, T, ref)
    osim_file = build_model.build(with_exo=cable is not None, path=os.path.join(OUT, f"model_{tag}.osim"))

    study = osim.MocoStudy()
    study.setName(tag)
    prob = study.updProblem()
    prob.setModelProcessor(osim.ModelProcessor(osim_file))
    prob.setTimeBounds(0, T)
    prob.setStateInfo("/jointset/knee/knee_angle/value", [math.radians(-10), math.radians(95)])
    prob.setStateInfo("/jointset/knee/knee_angle/speed", [-15, 15])
    for m in MUSCLES:
        prob.setStateInfo(f"/forceset/{m}/activation", [0.01, 1])
        prob.setControlInfo(f"/forceset/{m}", [0.01, 1])

    track = osim.MocoStateTrackingGoal("track_knee", 100.0)
    track.setReference(osim.TableProcessor(ref))
    track.setWeightForState("/jointset/knee/knee_angle/speed", 0.02)
    track.setAllowUnusedReferences(True)
    prob.addGoal(track)
    effort = osim.MocoControlGoal("effort", 1.0)
    effort.setWeightForControl("/forceset/knee_reserve", 50.0)
    if cable is not None:
        effort.setWeightForControl("/forceset/exo_cable", 0.0)
    prob.addGoal(effort)

    per = osim.MocoPeriodicityGoal("periodic")
    per.addStatePair(osim.MocoPeriodicityGoalPair("/jointset/knee/knee_angle/value"))
    per.addStatePair(osim.MocoPeriodicityGoalPair("/jointset/knee/knee_angle/speed"))
    for m in MUSCLES:
        per.addStatePair(osim.MocoPeriodicityGoalPair(f"/forceset/{m}/activation"))
    prob.addGoal(per)

    if cable is not None:                     # prescribe the cable force: control == F(t)/100 N
        fn = osim.PiecewiseLinearFunction()
        for p, F in zip(PHI[::2], cable[::2]):
            fn.addPoint(float(p / 100 * T), float(F / build_model.EXO_OPT_FORCE))
        cb = osim.MocoControlBoundConstraint()
        cb.addControlPath("/forceset/exo_cable")
        cb.setLowerBound(fn)
        cb.setEqualityWithLower(True)
        prob.addPathConstraint(cb)

    solver = study.initCasADiSolver()
    solver.set_num_mesh_intervals(MESH)
    solver.set_optim_convergence_tolerance(1e-3)
    solver.set_optim_constraint_tolerance(1e-4)
    solver.set_optim_max_iterations(4000)
    solver.set_verbosity(0)
    guess = solver.createGuess()
    guess.setStatesTrajectory(osim.TableProcessor(ref).process(), True, True)
    solver.setGuess(guess)

    sol = study.solve()
    ok = sol.success()
    if not ok:
        sol.unseal()
    sol.write(os.path.join(OUT, f"solution_{tag}.sto"))
    t = np.array(sol.getTimeMat())
    ph = t / T * 100
    res = dict(tag=tag, success=bool(ok), objective=float(sol.getObjective()), T=T, phase=ph,
               knee=np.degrees(sol.getStateMat("/jointset/knee/knee_angle/value")),
               knee_ref=curve(D["knee"][kin], ph),
               reserve_Nm=10.0 * np.array(sol.getControlMat("/forceset/knee_reserve")),
               act={m: np.array(sol.getStateMat(f"/forceset/{m}/activation")) for m in MUSCLES})
    res["exo_N"] = (build_model.EXO_OPT_FORCE * np.array(sol.getControlMat("/forceset/exo_cable"))
                    if cable is not None else np.zeros_like(t))
    print(f"  {tag:14s} success={ok}  objective={res['objective']:.3f}  "
          f"knee RMSE={np.sqrt(np.mean((res['knee'] - res['knee_ref'])**2)):.2f} deg  "
          f"reserve RMS={np.sqrt(np.mean(res['reserve_Nm']**2)):.2f} N*m")
    return res


def on_grid(res, key):
    return np.interp(PHI, res["phase"], res["act"][key] if key in res["act"] else res[key])


def groups(res, norm):
    """Paper-style normalization: each muscle / its no-exo peak; groups re-normalized to no-exo group peak."""
    a = {m: on_grid(res, m) / norm["musc"][m] for m in MUSCLES}
    g = {"quad": a["rect_fem"] + a["vas_lat"] + a["vas_med"],
         "hams": a["bifem_lh"] + a["bifem_sh"] + a["semiten"],
         "gas": a["gas_med"] + a["gas_lat"]}
    g = {k: v / norm["grp"][k] for k, v in g.items()}
    return {**a, **g}


def change(x, ref):
    return dict(peak=100 * (x.max() - ref.max()) / ref.max(), avg=100 * (x.mean() - ref.mean()) / ref.mean())


def main():
    quick = "--quick" in sys.argv
    print("Building model and checking moment arms...")
    path = build_model.build(True)
    build_model.build(False)
    ang, ma = build_model.moment_arms(path)
    ma_mm = {k: [round(-1000 * v, 1) for v in r] for k, r in ma.items()}

    print("Solving Moco problems (one kick cycle each)...")
    R = {"no_exo": solve("no_exo", "no_exo"),
         "assist_off": solve("assist_off", "assist_off", cable_profile("off")),
         "assist_on": solve("assist_on", "assist_on", cable_profile("on"))}
    sweep_F = [] if quick else [0, 80, 240, 320]
    for F in sweep_F:
        R[f"sweep_{F}"] = solve("assist_on", "assist_on", cable_profile("on", max(F, F_PRE)), tag=f"sweep_{F}")
    R["sweep_160"] = R["assist_on"]
    ADV = [] if quick else [5, 10, 15]
    for a in ADV:
        R[f"adv_{a}"] = solve("assist_on", "assist_on", cable_profile("on", 160, a), tag=f"adv_{a}")

    # normalization from the no-exo solution
    base = {m: on_grid(R["no_exo"], m) for m in MUSCLES}
    norm = {"musc": {m: base[m].max() for m in MUSCLES}}
    raw = {"quad": base["rect_fem"] / norm["musc"]["rect_fem"] + base["vas_lat"] / norm["musc"]["vas_lat"]
           + base["vas_med"] / norm["musc"]["vas_med"],
           "hams": sum(base[m] / norm["musc"][m] for m in ("bifem_lh", "bifem_sh", "semiten")),
           "gas": sum(base[m] / norm["musc"][m] for m in ("gas_med", "gas_lat"))}
    norm["grp"] = {k: v.max() for k, v in raw.items()}
    G = {k: groups(v, norm) for k, v in R.items()}

    comp = {}
    for key in ("quad", "rect_fem", "vas_lat", "vas_med", "hams", "gas"):
        on, off, no = G["assist_on"][key], G["assist_off"][key], G["no_exo"][key]
        comp[key] = dict(on=change(on, no), off=change(off, no), on_vs_off=change(on, off), paper=TABLE_II[key])

    sweep = []
    for F in sorted([0, 80, 160, 240, 320] if not quick else [160]):
        k = f"sweep_{F}"
        if k in G:
            c = change(G[k]["quad"], G["no_exo"]["quad"])
            sweep.append(dict(F_pk=F, torque_Nm_per_kg=float(cable_profile("on", max(F, F_PRE)).max() * RK / M),
                              quad_peak=c["peak"], quad_avg=c["avg"],
                              reserve_rms=float(np.sqrt(np.mean(R[k]["reserve_Nm"] ** 2)))))

    # exo effect at identical kinematics: compare with the F = 0 (spring only) solution
    def windows(x):
        strike = (PHI >= 8) & (PHI <= 50)
        rev = (PHI < 8) | (PHI > 92)
        return x[strike].max(), x[rev].max(), x.mean()
    ref0 = G.get("sweep_0", G["assist_on"])["quad"]
    s0, r0, a0 = windows(ref0)
    exo_effect = []
    for k in ["sweep_0", "sweep_80", "sweep_160", "sweep_240", "sweep_320"] + [f"adv_{a}" for a in ADV]:
        if k in G:
            s, r, a = windows(G[k]["quad"])
            exo_effect.append(dict(case=k, strike_peak=100 * (s - s0) / s0, reversal_peak=100 * (r - r0) / r0,
                                   average=100 * (a - a0) / a0, strike_peak_abs=float(s), reversal_peak_abs=float(r)))
    sn, rn, _ = windows(G["no_exo"]["quad"])
    so, ro, _ = windows(G["assist_on"]["quad"])
    phase_peaks = dict(no_exo_strike=float(sn), no_exo_reversal=float(rn), on_strike=float(so), on_reversal=float(ro),
                       strike_change_vs_noexo=100 * (so - sn) / sn)

    fit = {k: dict(success=v["success"], knee_rmse_deg=float(np.sqrt(np.mean((v["knee"] - v["knee_ref"]) ** 2))),
                   reserve_rms_Nm=float(np.sqrt(np.mean(v["reserve_Nm"] ** 2))), objective=v["objective"])
           for k, v in R.items()}
    out = dict(moment_arms_mm=dict(angles_deg=list(ang), **ma_mm), solutions=fit, comparison=comp, sweep=sweep,
               exo_effect=exo_effect, phase_peaks=phase_peaks)
    json.dump(out, open(os.path.join(OUT, "opensim_results.json"), "w"), indent=2, default=float)
    figures(R, G, comp, sweep, ang, ma_mm)
    report(out)


def figures(R, G, comp, sweep, ang, ma_mm):
    col = dict(no_exo="#4a5a60", assist_off="#a9b6ba", assist_on="#d9401c")
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    fig, ax = plt.subplots(2, 3, figsize=(13, 7))
    a = ax[0, 0]
    for k in ("assist_off", "no_exo", "assist_on"):
        a.plot(R[k]["phase"], R[k]["knee_ref"], c=col[k], lw=1, ls=":")
        a.plot(R[k]["phase"], R[k]["knee"], c=col[k], label=k.replace("_", " "))
    a.set(title="Knee angle: Moco (solid) vs paper (dotted)", xlabel="kick cycle %", ylabel="deg"); a.legend(frameon=False)
    a = ax[0, 1]
    for k in ("assist_off", "no_exo", "assist_on"):
        a.plot(PHI, G[k]["quad"], c=col[k], label=f"OpenSim {k.replace('_', ' ')}")
    for k in ("no_exo", "assist_on"):
        q = np.array(D["quad"][k]); a.plot(PHI, q / max(D["quad"]["no_exo"]), c=col[k], ls="--", lw=1)
    a.set(title="Quadriceps (RF+VL+VM), normalized to no-exo peak\n(dashed = paper EMG)", xlabel="kick cycle %"); a.legend(frameon=False, fontsize=7)
    a = ax[0, 2]
    for m, c in (("rect_fem", "#1d6aa8"), ("vas_lat", "#d9401c"), ("vas_med", "#1f8a5b"), ("vas_int", "#b7791f")):
        a.plot(R["no_exo"]["phase"], R["no_exo"]["act"][m], c=c, ls=":", lw=1)
        a.plot(R["assist_on"]["phase"], R["assist_on"]["act"][m], c=c, label=m)
    a.set(title="Absolute activation: no exo (dotted) vs assist on", xlabel="kick cycle %", ylabel="activation (0-1)"); a.legend(frameon=False, fontsize=7)
    a = ax[1, 0]
    keys = ["quad", "rect_fem", "vas_lat", "vas_med", "hams", "gas"]
    x = np.arange(len(keys))
    pv = [comp[k]["paper"]["on"][0] for k in keys]; pe = [comp[k]["paper"]["on"][1] for k in keys]
    a.bar(x - .2, pv, .4, yerr=pe, color="#d9401c", alpha=.8, capsize=3, label="paper (mean ± SEM)")
    a.bar(x + .2, [comp[k]["on"]["peak"] for k in keys], .4, color="#1d6aa8", label="OpenSim")
    a.axhline(0, c="k", lw=.5); a.set_xticks(x, ["Quad", "RF", "VL", "VM", "Hams", "Gast"])
    a.set(title="Peak activation, assist on vs no exo (%)"); a.legend(frameon=False, fontsize=7)
    a = ax[1, 1]
    a.plot(R["assist_on"]["phase"], R["assist_on"]["exo_N"] * RK / M, c="#d9401c", label="cable torque (prescribed)")
    a.plot(R["no_exo"]["phase"], R["no_exo"]["reserve_Nm"] / M, c="#4a5a60", lw=1, label="reserve, no exo")
    a.plot(R["assist_on"]["phase"], R["assist_on"]["reserve_Nm"] / M, c="#1d6aa8", lw=1, label="reserve, assist on")
    a.set(title="Exo torque and residual (reserve) torque", xlabel="kick cycle %", ylabel="N·m/kg"); a.legend(frameon=False, fontsize=7)
    a = ax[1, 2]
    if len(sweep) > 1:
        a.plot([s["torque_Nm_per_kg"] for s in sweep], [s["quad_peak"] for s in sweep], "o-", c="#d9401c", label="peak quad")
        a.plot([s["torque_Nm_per_kg"] for s in sweep], [s["quad_avg"] for s in sweep], "s-", c="#1d6aa8", label="average quad")
        a.errorbar([0.205], [-20.9], yerr=[7.5], fmt="*", c="k", ms=10, label="paper")
        a.set(title="Dose-response (OpenSim)", xlabel="peak exo torque (N·m/kg)", ylabel="% vs no exo"); a.legend(frameon=False, fontsize=7)
    else:
        for k, r in ma_mm.items():
            if k in ("rect_fem", "bifem_sh", "gas_med", "exo_cable"):
                a.plot(ang, r, label=k)
        a.set(title="Moment arms (mm, + extensor)", xlabel="knee angle (deg)"); a.legend(frameon=False, fontsize=7)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "opensim_results.png"), dpi=150); plt.close(fig)


def report(o):
    c, s = o["comparison"], o["solutions"]
    L = ["# OpenSim Moco results: knee-extension module", "",
         "Muscle-driven tracking simulations (OpenSim 4.5 + Moco, DeGroote-Fregly muscles, CasADi solver).",
         "The exo cable force is prescribed from the paper (Fig. 10b), and no EMG is used as input.", "",
         "## Solver fit", "| Case | Converged | Knee RMSE (deg) | Reserve RMS (N·m) |", "|---|---|---|---|"]
    L += [f"| {k} | {v['success']} | {v['knee_rmse_deg']:.2f} | {v['reserve_rms_Nm']:.2f} |" for k, v in s.items()]
    L += ["", f"Exo cable moment arm in the model: {o['moment_arms_mm']['exo_cable'][1]:.1f}–{max(o['moment_arms_mm']['exo_cable']):.1f} mm "
          "(paper benchtop 99.01 ± 2.99 mm).", "",
          "## Assist-on vs no-exo (peak / average activation change)", "| Muscle | OpenSim peak | OpenSim avg | Paper peak | Paper avg |",
          "|---|---|---|---|---|"]
    names = dict(quad="Quadriceps", rect_fem="Rectus femoris", vas_lat="Vastus lateralis", vas_med="Vastus medialis",
                 hams="Hamstrings", gas="Gastrocnemius*")
    for k, n in names.items():
        p = c[k]["paper"]
        L.append(f"| {n} | {c[k]['on']['peak']:+.1f} % | {c[k]['on']['avg']:+.1f} % | {p['on'][0]:+.1f} ± {p['on'][1]} % {p['on'][2]} "
                 f"| {p['on_avg'][0]:+.1f} ± {p['on_avg'][1]} % {p['on_avg'][2]} |")
    L += ["", "## Assist-off vs no-exo (peak)", "| Muscle | OpenSim | Paper |", "|---|---|---|"]
    L += [f"| {n} | {c[k]['off']['peak']:+.1f} % | {c[k]['paper']['off'][0]:+.1f} ± {c[k]['paper']['off'][1]} % |" for k, n in names.items()]
    if len(o["sweep"]) > 1:
        L += ["", "## Threshold study: assist force sweep", "| F_pk (N) | Peak torque (N·m/kg) | Quad peak | Quad avg | Reserve RMS (N·m) |",
              "|---|---|---|---|---|"]
        L += [f"| {w['F_pk']} | {w['torque_Nm_per_kg']:.3f} | {w['quad_peak']:+.1f} % | {w['quad_avg']:+.1f} % | {w['reserve_rms']:.2f} |" for w in o["sweep"]]
    pp = o["phase_peaks"]
    L += ["", "## Where the quadriceps peak sits",
          f"* Strike-phase peak (8-50 %): no exo {pp['no_exo_strike']:.2f} -> assist on {pp['on_strike']:.2f} "
          f"({pp['strike_change_vs_noexo']:+.1f} %).",
          f"* Flexion-to-extension reversal (MKF, 92-8 %): no exo {pp['no_exo_reversal']:.2f} -> assist on {pp['on_reversal']:.2f}.",
          "  At the reversal the quadriceps has to stop the fin plus its entrained water. The paper's profile gives only "
          "~0.04 N·m/kg there, so the overall peak moves to the reversal.",
          "", "## Exo effect at identical (assist-on) kinematics, relative to cable force = 0",
          "| Case | Strike peak | Reversal peak | Average |", "|---|---|---|---|"]
    names2 = {"sweep_0": "0 N", "sweep_80": "80 N", "sweep_160": "160 N (paper)", "sweep_240": "240 N", "sweep_320": "320 N",
              "adv_5": "160 N, onset 5 % earlier", "adv_10": "160 N, onset 10 % earlier", "adv_15": "160 N, onset 15 % earlier"}
    L += [f"| {names2.get(e['case'], e['case'])} | {e['strike_peak']:+.1f} % | {e['reversal_peak']:+.1f} % | {e['average']:+.1f} % |"
          for e in o["exo_effect"]]
    L += ["", "\\* Only the knee-flexor role of the gastrocnemius is modeled (ankle fixed), so its change is not comparable to the paper.",
          "Each condition tracks its own measured knee trajectory, so kinematic adaptation is included and gait "
          "changes at the hip and ankle are not.",
          "Open `model_*.osim` in the OpenSim GUI and load `solution_*.sto` (File > Load Motion) to animate."]
    open(os.path.join(OUT, "REPORT_opensim.md"), "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
