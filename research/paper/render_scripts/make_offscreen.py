"""
Offscreen evidence renders (mujoco.Renderer, 1600 px and wider) for Sim D, E1-E4 and the water-load check.

    python make_offscreen.py                 simulate every run (6 processes, ~1.5 min) and render every image
    python make_offscreen.py e2_hx711_10     only images whose file name starts with a given prefix
    python make_offscreen.py --resim         re-simulate even if render_scripts/_cache/*.npz exists

Writes ../renders/*.png, ../renders/plan.json (the frames, their values and the physics-step numbers that
make_viewer_shots.py pauses at) and ../renders/MANIFEST.md.
"""
import json
import multiprocessing as mp
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import cases
from cases import GEAR, KT, RENDERS, RUNS, load
from exo_params import BODY_MASS

KEY_W, KEY_H, TILE_W, TILE_H = 1600, 900, 800, 450
PLAN = os.path.join(RENDERS, "plan.json")
WHITE, YEL, GREY = (235, 235, 235), (255, 210, 60), (150, 165, 180)


def font(px, bold=False):
    return ImageFont.truetype("consolab.ttf" if bold else "consola.ttf", int(px))


# ------------------------------------------------------------------------------------------------ frame values
def frame(r, i, rows, tag=None, label=None):
    i = int(i)
    head = [("sim time", f"{r['t'][i]:.4f} s", False),
            ("kick (right leg)", f"#{int(r['kick'][i])}   phase {r['phase'][i]:5.1f} %", False)]
    return dict(run=r["name"], i=i, step=int(r["step"][i]), t=float(r["t"][i]), kick=int(r["kick"][i]),
                phase=float(r["phase"][i]), T=float(r["T"][i]), rows=head + rows, tag=tag, label=label)


def rows_cable(r, i):
    return [("true cable force", f"{r['T'][i]:6.1f} N", True),
            ("exo knee torque", f"{r['tau_exo'][i]:5.1f} N*m ({r['tau_exo'][i] / BODY_MASS:.3f} N*m/kg)", False),
            ("knee angle", f"{r['knee'][i]:5.1f} deg", False),
            ("motor torque", f"{r['tau'][i]:5.1f} N*m", False),
            ("controller cycle p", f"{r['p'][i]:5.1f} %", False)]


def segment(p):
    return ("return stroke, p 55-60 %" if 55 <= p < 62 else "assist, p 10-55 %" if 10 <= p < 55 else
            "pre-tension, p 0-10 %" if p < 10 else "slack")


def rows_motor(r, i):
    tau, qd, p = r["tau"][i], r["qd"][i], r["p"][i]
    return [("motor torque (output)", f"{tau:+6.2f} N*m   (limit 16)", True),
            ("motor speed (output)", f"{qd:+6.2f} rad/s  (rotor {qd * GEAR * 30 / np.pi:+5.0f} rpm)", False),
            ("phase current |tau|/(6*Kt)", f"{abs(tau) / (GEAR * KT):5.1f} A", True),
            ("peak |tau| within +-2.5 ms", f"{np.abs(r['tau'][i - 5:i + 5]).max():5.2f} N*m  "
             f"({np.abs(r['tau'][i - 5:i + 5]).max() / (GEAR * KT):4.1f} A, one 5 ms command step)", False),
            ("cable force", f"{r['T'][i]:6.1f} N", False),
            ("controller cycle p", f"{p:5.1f} %  ({segment(p)})", False)]


def rows_adc(r, i):
    T, a = r["T"][i], r["adc"][i]
    rd = ("ideal sensor: true force + 0.5 N noise", None) if np.isnan(a) else (f"{a:6.1f} N", f"{a - T:+6.1f} N")
    out = [("TRUE cable force", f"{T:6.1f} N", True), ("reading the controller sees", rd[0], True)]
    if rd[1]:
        out.append(("reading - true", rd[1], False))
    return out + [("Eq.4 sample, 30 % key (last cycle)", f"{r['F1'][i]:6.1f} N  (target 160 N)", False),
                  ("exo knee torque", f"{r['tau_exo'][i]:5.1f} N*m", False)]


def rows_imu(r, i):
    k, m = r["knee"][i], r["knee_imu"][i]
    return [("knee angle TRUE", f"{k:6.2f} deg", True), ("knee angle IMU (controller)", f"{m:6.2f} deg", True),
            ("IMU error", f"{m - k:+6.2f} deg", False),
            ("IMU theta_k - theta_k-2", f"{m - r['knee_imu'][i - 20]:+5.2f} deg  (trigger: 45<theta<75, 0..1)", False)]


def rows_water(r, i):
    return [("knee demand (extensor)", f"{r['tau_mus'][i]:+6.1f} N*m", True),
            ("exo knee torque", f"{r['tau_exo'][i]:+6.1f} N*m", True),
            ("cable force", f"{r['T'][i]:6.1f} N", True),
            ("motor torque", f"{r['tau'][i]:+6.2f} N*m", False),
            ("knee angle", f"{r['knee'][i]:5.1f} deg", False)]


def cmp(what, v, ref, why):
    """'what: v vs ref (+x %)', plus the reason when they differ by more than 3 %."""
    dv = 100 * (v / ref - 1) if ref else float("nan")
    return f"{what}: {v:.2f} here vs {ref:.2f} reference ({dv:+.1f} %)" + (f" -- {why}" if abs(dv) > 3 else "")


ONE_KICK = ("single kick vs the 20-kick mean of per-kick, 1 %-phase-bin-averaged peaks "
            "(binning lowers peaks; kick-to-kick SD is about 29 N)")


def hp_torque(r):
    """e4_encoder.chatter() per step: torque minus its 10 ms moving mean, and the +-10 ms local RMS of that."""
    hp = r["tau"] - np.convolve(r["tau"], np.ones(20) / 20, mode="same")
    loc = np.sqrt(np.convolve(hp ** 2, np.ones(41) / 41, mode="same"))
    return hp, loc


# ------------------------------------------------------------------------------------------------ the plan
def build_plan():
    R = {n: load(n) for n in RUNS}
    d = R["default"]
    for r in R.values():                                  # same seed -> same steps and the same kick sequence
        assert np.array_equal(r["step"], d["step"]) and np.array_equal(r["kick"], d["kick"]), r["name"]
    starts = np.where(np.diff(d["kick"]) > 0)[0] + 1
    nK = int(d["kick"][starts[d["t"][starts] >= cases.T_KICK][0]])
    K = np.where(d["kick"] == nK)[0]
    kick_txt = f"kick #{nK} ({d['t'][K[0]]:.3f}-{d['t'][K[-1]]:.3f} s)"
    imgs, live = [], []

    def nearest(r, idx, ph):
        return int(idx[np.argmin(np.abs(r["phase"][idx] - ph))])

    def span(r, ph0, ph1, key, n=6):
        pick = [nearest(r, K, p) for p in np.linspace(ph0, ph1, n)]
        if ph0 <= r["phase"][key] <= ph1:
            pick[int(np.argmin([abs(j - key) for j in pick]))] = key
        else:                                             # key outside the requested range: show it in addition
            pick = pick[1:] + [key] if r["phase"][key] > ph1 else [key] + pick[:-1]
        return sorted(set(pick))

    def add(file, case, camera, kind, frames, header=None, cols=None, key=None, check=""):
        imgs.append(dict(file=file, case=case, camera=camera, kind=kind, frames=frames, header=header, cols=cols,
                         key=key, check=check, runs=list(dict.fromkeys(f["run"] for row in frames for f in row))))

    def key_and_range(fam, case, r, camera, rows, key, tag, idx, header, check="", live_title=None):
        add(f"{fam}_key.png", case, camera, "key", [[frame(r, key, rows(r, key), tag)]], check=check)
        fr = [frame(r, j, rows(r, j), tag if j == key else None) for j in idx]
        header += f" | frames at {fr[0]['phase']:.1f}-{fr[-1]['phase']:.1f} % of the kick"
        add(f"{fam}_range.png", case, camera, "sheet", [fr[:3], fr[3:]] if len(fr) > 3 else [fr], header, key=key)
        live.append(dict(name=f"live_{fam}", case=case, run=r["name"], camera=camera,
                         keys=[dict(frame(r, key, rows(r, key), tag), file=f"live_{fam}.png")]))

    ref = lambda f: json.load(open(os.path.join(cases.RESULTS, f)))

    # --- Sim D baseline: peak cable force of kick K, range 0-40 %
    r = d
    k = int(K[np.argmax(r["T"][K])])
    key_and_range("simD_baseline", "Sim D baseline (assist on, ideal sensors)", r, "knee_closeup_R", rows_cable, k,
                  "KEY: peak cable force of this kick", span(r, 0, 40, k),
                  f"Sim D baseline | {kick_txt}, 0-40 % of the kick | frame with border = peak cable force",
                  check=cmp(f"kick #{nK} peak cable force (N) vs run summary cable_peak", r["T"][k],
                            r["summary"]["cable_peak"], ONE_KICK))

    # --- E1: max |motor torque| (return stroke) and the assist peak, range +-50 ms
    e1 = ref("e1_power.json")["mission"]
    k = int(K[np.argmax(np.abs(r["tau"][K]))])
    assist = K[(r["p"][K] >= 10) & (r["p"][K] < 55)]
    ka = int(assist[np.argmax(np.abs(r["tau"][assist]))])
    sat = r["t"][K][np.abs(r["tau"][K]) >= 15.999]
    chk = (cmp("phase current (A) vs e1_power.json i_peak", abs(r["tau"][k]) / (GEAR * KT), e1["i_peak"], "") +
           f"; |tau| at the 16 N*m limit for {len(sat)} physics steps ({len(sat) * 0.5:.1f} ms) in this kick,"
           f" at p = {r['p'][k]:.1f} %")
    add("e1_power_stage_key_return_stroke.png", "E1 power stage", "actuators", "key",
        [[frame(r, k, rows_motor(r, k), "KEY: max |motor torque| of the kick = peak phase current")]], check=chk)
    add("e1_power_stage_key_assist_peak.png", "E1 power stage", "actuators", "key",
        [[frame(r, ka, rows_motor(r, ka), "KEY: assist peak (max |motor torque|, p 10-55 %)")]],
        check=f"assist peak {abs(r['tau'][ka]) / (GEAR * KT):.1f} A; REPORT_experiments.md: assist draws 13-19 A")
    off = [-100, -55, -25, 0, 25, 100]          # physics steps (0.5 ms); not multiples of the 5 ms command step
    fr = [frame(r, k + o, rows_motor(r, k + o), "KEY: max |motor torque|" if o == 0 else None) for o in off]
    add("e1_power_stage_range_pm50ms.png", "E1 power stage", "actuators", "sheet", [fr[:3], fr[3:]],
        f"E1 power stage (Sim D, assist on) | {kick_txt} | -50, -27.5, -12.5, 0, +12.5, +50 ms around the max "
        f"|motor torque| (end of the return-stroke rewind, p = {r['p'][k]:.1f} %)", key=k)
    live.append(dict(name="live_e1_power_stage", case="E1 power stage", run="default", camera="actuators",
                     keys=[dict(frame(r, ka, rows_motor(r, ka), "assist peak"), file="live_e1_power_stage_assist_peak.png"),
                           dict(frame(r, k, rows_motor(r, k), "max |motor torque| = peak phase current"),
                                file="live_e1_power_stage_return_stroke.png")]))

    # --- E2: four ADCs, true peak of kick K, range 0-35 %, plus all four at one instant
    e2 = {row["case"].split(" (")[0]: row for row in ref("e2_adc.json")}
    E2 = [("e2_ideal", "default", "Ideal"), ("e2_hx711_10sps", "adc_hx10", "HX711 @ 10 SPS"),
          ("e2_hx711_80sps", "adc_hx80", "HX711 @ 80 SPS"), ("e2_ads1220_1000sps", "adc_ads1k", "ADS1220 @ 1000 SPS")]
    for fam, run, jkey in E2:
        r = R[run]
        k = int(K[np.argmax(r["T"][K])])
        key_and_range(fam, f"E2 load-cell ADC: {jkey}", r, "knee_closeup_R", rows_adc, k,
                      "KEY: true peak cable force of this kick", span(r, 0, 35, k),
                      f"E2 load-cell ADC: {jkey} | {kick_txt}, 0-35 % of the kick | border = true peak cable force",
                      check=cmp(f"kick #{nK} true peak (N) vs e2_adc.json cable_peak "
                                f"(SD {e2[jkey]['cable_peak_sd']:.1f} N)", r["T"][k], e2[jkey]["cable_peak"], ONE_KICK))
    rh = R["adc_hx10"]
    k = int(K[np.argmax(rh["T"][K])])
    fr = [frame(R[run], k, rows_adc(R[run], k), label=lab) for _, run, lab in E2]
    add("e2_compare_4adc_same_instant.png", "E2 load-cell ADC (4 cases)", "knee_closeup_R", "sheet", [fr[:2], fr[2:]],
        f"E2: the four ADC cases at the same instant, t = {rh['t'][k]:.4f} s | = true peak of the HX711 @ 10 SPS case,"
        f" {kick_txt} | same seed, same kick")

    # --- E3: ICM-42688-P vs + soft tissue: trigger of kick K, range 85-95 %, triggers of kicks K..K+5
    e3 = ref("e3_imu.json")
    j3 = {"imu_icm": next(x for x in e3 if x["case"] == "TDK ICM-42688-P, tau 0.5 s"),
          "imu_icm_soft": next(x for x in e3 if x.get("soft_tissue"))}
    trig_rows = []
    for fam, run in (("e3_icm42688p", "imu_icm"), ("e3_icm42688p_softtissue", "imu_icm_soft")):
        r = R[run]
        ti = np.where(np.diff(r["ntrig"]) > 0)[0] + 1
        k = int(ti[r["kick"][ti] == nK][0])
        trig_rows.append({int(r["kick"][j]): int(j) for j in ti})
        key_and_range(fam, f"E3 IMU trigger: {RUNS[run][0]}", r, "overview", rows_imu, k,
                      "TRIGGER (controller detected the PD point)", span(r, 85, 95, k),
                      f"E3 IMU trigger: {RUNS[run][0]} | {kick_txt}, requested 85-95 % of the kick | border = TRIGGER",
                      check=f"this frame IMU error {r['knee_imu'][k] - r['knee'][k]:+.2f} deg; e3_imu.json knee_err_rms "
                            f"{j3[run]['knee_err_rms']:.2f} deg, trigger {j3[run]['trig_phase_median']:.1f} +/- "
                            f"{j3[run]['trig_phase_sd']:.2f} %")
    kicks = [n for n in range(nK, nK + 6) if all(n in tr for tr in trig_rows)]
    grid, sd = [], []
    for n in kicks:
        grid.append([frame(R[run], tr[n], rows_imu(R[run], tr[n]), f"TRIGGER at {R[run]['phase'][tr[n]]:.1f} % of kick")
                     for run, tr in zip(("imu_icm", "imu_icm_soft"), trig_rows)])
    for c, run in enumerate(("imu_icm", "imu_icm_soft")):
        sd.append(float(np.std([g[c]["phase"] for g in grid])))
    add("e3_trigger_events_6kicks.png", "E3 IMU trigger (2 cases)", "overview", "sheet", grid,
        f"E3: trigger events of kicks #{kicks[0]}-#{kicks[-1]} (one row per kick, same seed) | trigger-phase SD "
        f"over these {len(kicks)} kicks: {sd[0]:.2f} % vs {sd[1]:.2f} %",
        cols=[RUNS["imu_icm"][0], RUNS["imu_icm_soft"][0]],
        check=f"trigger-phase SD over {len(kicks)} kicks {sd[0]:.2f} / {sd[1]:.2f} % vs e3_imu.json (kicks 4-52) "
              f"{j3['imu_icm']['trig_phase_sd']:.2f} / {j3['imu_icm_soft']['trig_phase_sd']:.2f} %")

    # --- E4: 24 vs 8 bit, instant of the largest local torque chatter (8 bit) in kick K, range +-40 ms
    e4 = {row["bits"]: row for row in ref("e4_encoder.json")}
    hp = {run: hp_torque(R[run]) for run in ("enc24", "enc8")}

    def rows_enc(r, i):
        h, loc = hp[r["name"]]
        return [("motor torque", f"{r['tau'][i]:+6.2f} N*m", True),
                ("10 ms moving mean", f"{r['tau'][i] - h[i]:+6.2f} N*m", False),
                ("chatter = torque - mean", f"{h[i]:+6.2f} N*m", True),
                ("RMS chatter, +-10 ms", f"{loc[i]:5.2f} N*m", True),
                ("added by 8 bit (paired), +-10 ms", f"{np.sqrt(max(0.0, hp['enc8'][1][i] ** 2 - hp['enc24'][1][i] ** 2)):5.2f}"
                 f" N*m RMS", False),
                ("controller cycle p", f"{r['p'][i]:5.1f} %  ({segment(r['p'][i])})", False)]

    k = int(K[np.argmax(hp["enc8"][1][K])])
    kc = {run: float(np.sqrt(np.mean(hp[run][0][K] ** 2))) for run in hp}
    add_k = np.sqrt(max(0.0, kc["enc8"] ** 2 - kc["enc24"] ** 2))
    j_add = np.sqrt(e4[8]["torque_chatter_Nm"] ** 2 - e4[24]["torque_chatter_Nm"] ** 2)
    rec = {run: R[run]["summary"]["chatter_40_60s"] for run in hp}
    for fam, run in (("e4_enc24", "enc24"), ("e4_enc8", "enc8")):
        r = R[run]
        bits = 24 if run == "enc24" else 8
        add(f"{fam}_key.png", f"E4 encoder: {RUNS[run][0]}", "actuators", "key",
            [[frame(r, k, rows_enc(r, k), "KEY: largest local torque chatter of the kick (8-bit run)")]],
            check=cmp("RMS chatter (N*m) recomputed on e4's 40-60 s window vs e4_encoder.json", rec[run],
                      e4[bits]["torque_chatter_Nm"], "") + f"; kick #{nK} alone: {kc[run]:.3f} N*m")
        live.append(dict(name=f"live_{fam}", case=f"E4 encoder: {RUNS[run][0]}", run=run, camera="actuators",
                         keys=[dict(frame(r, k, rows_enc(r, k), "largest local torque chatter (8-bit run)"),
                                    file=f"live_{fam}.png")]))
    off = [-40, -20, 0, 20, 40]
    grid = [[frame(R[run], k + 2 * o, rows_enc(R[run], k + 2 * o), "KEY" if o == 0 else None) for run in ("enc24", "enc8")]
            for o in off]
    add("e4_range_pm40ms_24bit_vs_8bit.png", "E4 encoder (2 cases)", "actuators", "sheet", grid,
        f"E4 encoder | {kick_txt} | -40..+40 ms around the largest 8-bit chatter (p = {R['enc8']['p'][k]:.1f} %, "
        f"{segment(R['enc8']['p'][k])}) | kick RMS chatter {kc['enc24']:.2f} vs {kc['enc8']:.2f} N*m, "
        f"added by 8 bit {add_k:.2f} N*m", cols=[RUNS["enc24"][0], RUNS["enc8"][0]], key=k,
        check=cmp(f"added chatter (N*m), kick #{nK} vs e4_encoder.json (40-60 s window)", add_k, j_add,
                  "one kick at 102-105 s vs the 40-60 s window; recomputed on 40-60 s here: "
                  f"{np.sqrt(rec['enc8'] ** 2 - rec['enc24'] ** 2):.2f} N*m"))

    # --- water-load sensitivity: peak knee demand in the strike phase (0-50 %), range 0-50 %, 2 x 2 same instant
    W = [("water_m0_full", "water_m0_full"), ("water_m0_low", "water_m0_low"), ("water_m2_full", "default"),
         ("water_m2_low", "water_m2_low")]
    wl = {"default": "assist on, water (1, 1)"}
    for fam, run in W:
        r = R[run]
        strike = K[r["phase"][K] <= 50]
        k = int(strike[np.argmax(r["tau_mus"][strike])])
        s = r["summary"]
        key_and_range(fam, f"Water load: {wl.get(run, RUNS[run][0])}", r, "overview", rows_water, k,
                      "KEY: peak knee demand, strike phase", span(r, 0, 50, k),
                      f"Water load: {wl.get(run, RUNS[run][0])} | {kick_txt}, 0-50 % (strike phase) | border = peak knee demand",
                      check=f"kick #{nK}: demand {r['tau_mus'][k]:.1f} N*m, cable {r['T'][k]:.1f} N; run summary "
                            f"(20-kick mean): muscle_peak {s['muscle_peak']:.1f} N*m, cable_peak "
                            f"{s['cable_peak'] or 0:.1f} N, motor_peak {s['motor_peak'] or 0:.2f} N*m")
    r0 = R["water_m0_full"]
    strike = K[r0["phase"][K] <= 50]
    k = int(strike[np.argmax(r0["tau_mus"][strike])])
    fr = [frame(R[run], k, rows_water(R[run], k), label=wl.get(run, RUNS[run][0])) for _, run in W]
    add("water_compare_2x2_same_instant.png", "Water load (4 cases)", "overview", "sheet", [fr[:2], fr[2:]],
        f"Water-load sensitivity: four runs at the same instant, t = {r0['t'][k]:.4f} s | = peak knee demand of the "
        f"no-exo full-water run, {kick_txt} | same seed, same kinematics")
    return dict(kick=nK, images=imgs, live=live)


# ------------------------------------------------------------------------------------------------ drawing
def panel(img, f, title, s=1.0, foot=None):
    """Burn a clean text table into the top-left corner of one rendered frame."""
    d = ImageDraw.Draw(img, "RGBA")
    fn, fb, lh = font(19 * s), font(21 * s, True), int(25 * s)
    w = max(len(a) for a, _, _ in f["rows"])
    lines = [(title, fb, WHITE)] + ([(f["tag"], fb, YEL)] if f["tag"] else [])
    lines += [(f"{a:<{w}}  {b}", fn, YEL if e else WHITE) for a, b, e in f["rows"]]
    width = max(d.textlength(t, font=ff) for t, ff, _ in lines) + 24 * s
    d.rectangle([8 * s, 8 * s, 8 * s + width, 8 * s + 14 * s + lh * len(lines)], fill=(5, 12, 22, 225))
    y = 15 * s
    for t, ff, c in lines:
        d.text((20 * s, y), t, font=ff, fill=c)
        y += lh
    if foot:
        ff = font(15 * s)
        tw = d.textlength(foot, font=ff)
        d.rectangle([8, img.height - 34 * s, 20 + tw, img.height - 8], fill=(5, 12, 22, 210))
        d.text((14, img.height - 30 * s), foot, font=ff, fill=GREY)


def draw(shell, R, im):
    cam = im["camera"]
    if im["kind"] == "key":
        f = im["frames"][0][0]
        img = Image.fromarray(shell.render(R[f["run"]], f["i"], cam, KEY_W, KEY_H))
        panel(img, f, im["case"], 1.0, foot=f"{RUNS[f['run']][2]}  ->  exp_common.run(seed=1, 120 s) | "
                                          f"offscreen mujoco.Renderer {KEY_W}x{KEY_H}, camera '{cam}'")
        return img
    grid, cols = im["frames"], im["cols"]
    nr, nc = len(grid), max(len(row) for row in grid)
    W = nc * TILE_W
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))

    def wrap(parts, ff, sep):
        out = [parts[0]]
        for p in parts[1:]:
            if probe.textlength(out[-1] + sep + p, font=ff) < W - 32:
                out[-1] += sep + p
            else:
                out.append(p)
        return out

    fb, fs = font(20, True), font(15)
    lines = [(t, fb, WHITE, 30) for t in wrap(im["header"].split(" | "), fb, " | ")]
    lines += [(t, fs, GREY, 22) for t in wrap([RUNS[n][2] for n in im["runs"]] + ["-> exp_common.run(seed=1, 120 s)"],
                                               fs, "  |  ")]
    lines.append((f"offscreen mujoco.Renderer, tiles {TILE_W}x{TILE_H}, camera '{cam}', Simulation D", fs, GREY, 22))
    head = 20 + sum(x[3] for x in lines) + (34 if cols else 0)
    sheet = Image.new("RGB", (W, head + nr * TILE_H), (5, 12, 22))
    d = ImageDraw.Draw(sheet)
    y = 12
    for t, ff, c, h in lines:
        d.text((16, y), t, font=ff, fill=c)
        y += h
    if cols:
        for c, name in enumerate(cols):
            d.text((c * TILE_W + 16, y + 2), name, font=font(19, True), fill=YEL)
    for ri, row in enumerate(grid):
        for c, f in enumerate(row):
            tile = Image.fromarray(shell.render(R[f["run"]], f["i"], cam, TILE_W, TILE_H))
            t = (f"{f['label']} | " if f.get("label") else "") + f"t = {f['t']:.4f} s   phase {f['phase']:.1f} %"
            panel(tile, dict(f, rows=f["rows"][2:]), t, 0.62)
            if f["tag"] or (im["key"] is not None and f["i"] == im["key"]):
                ImageDraw.Draw(tile).rectangle([1, 1, TILE_W - 2, TILE_H - 2], outline=YEL, width=5)
            sheet.paste(tile, (c * TILE_W, head + ri * TILE_H))
    return sheet


def main(args):
    os.makedirs(RENDERS, exist_ok=True)
    resim = "--resim" in args
    prefixes = [a for a in args if not a.startswith("--")]
    need = [n for n in RUNS if resim or not os.path.exists(os.path.join(cases.CACHE, n + ".npz"))]
    if need:
        print("simulating", need, flush=True)
        with mp.Pool(min(6, len(need))) as pool:
            for n in pool.imap_unordered(cases.simulate, need):
                print("  done", n, flush=True)
    plan = build_plan()
    json.dump(plan, open(PLAN, "w"), indent=1)
    R = {n: load(n) for n in RUNS}
    shell = cases.Shell()
    for im in plan["images"]:
        if prefixes and not any(im["file"].startswith(p) for p in prefixes):
            continue
        draw(shell, R, im).save(os.path.join(RENDERS, im["file"]))
        print("wrote", im["file"], flush=True)
    cases.write_manifest()


if __name__ == "__main__":
    main(sys.argv[1:])
