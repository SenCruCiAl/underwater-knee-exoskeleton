"""
Paper figures (vector SVG + PDF, and 600 dpi PNG for the Word manuscript).

Style follows the dataviz method: validated categorical palette (slots 1-6, CVD-checked with
validate_palette.js; slots 2-5 are below 3:1 contrast, so every chart carries a legend and direct labels),
system sans, 2 px lines, >= 8 px markers with a surface ring, hairline solid gridlines, one y-axis per panel,
text in ink colours only. Uncertainty is the 95 % confidence interval over seeds (E5).

    python make_paper_figures.py      ->  fig02_power_stage.*, fig03_loadcell_adc.*, fig04_adc_map.*,
                                          fig05_imu.*, fig06_encoder.*, fig07_water_load.*
"""
import json
import os

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter, NullFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", "..", "experiments", "results"))

# ---------------------------------------------------------------- style
S = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]     # categorical slots 1-6
INK, INK2, GRID, AXIS, SURF = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ffffff"
W1, W2 = 3.5, 7.16                                                            # IEEE column / page width, in
mpl.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 7.5, "axes.titlesize": 8, "axes.labelsize": 7.5,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "text.color": INK,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": AXIS,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5,
    "ytick.major.size": 2.5, "xtick.minor.size": 1.5, "ytick.minor.size": 1.5, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.5, "grid.linestyle": "-", "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.5, "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round", "legend.frameon": False, "savefig.dpi": 600, "svg.fonttype": "none",
    "pdf.fonttype": 42, "figure.dpi": 150, "axes.titlelocation": "left", "axes.titleweight": "semibold",
    "axes.titlecolor": INK, "axes.titlepad": 6,
})
MK = dict(markersize=5.2, markeredgecolor=SURF, markeredgewidth=1.0)          # >= 8 px dot with a surface ring


def save(fig, name):
    for ext in ("svg", "pdf", "png"):
        fig.savefig(os.path.join(HERE, f"{name}.{ext}"), bbox_inches="tight", pad_inches=0.03, facecolor=SURF)
    plt.close(fig)
    print("wrote", name)


def load(name):
    return json.load(open(os.path.join(RES, name)))


def e5(group, case, key):
    for s in E5["summary"]:
        if s["group"] == group and s["case"] == case and key in s:
            return s[key]["mean"], (s[key]["ci"] or 0.0)
    raise KeyError((group, case, key))


def hbar(ax, y, x0, x1, h, color, round_end=True):
    """Horizontal bar, 4 px-style rounded data end, square at the baseline."""
    ax.add_patch(plt.Rectangle((x0, y - h / 2), x1 - x0, h, color=color, lw=0))
    if round_end and x1 > x0:
        r = min(0.35 * h, 0.5 * (x1 - x0))
        ax.add_patch(plt.Rectangle((x1 - r, y - h / 2), r, h, color=SURF, lw=0, zorder=2))
        ax.add_patch(FancyBboxPatch((x1 - 2 * r, y - h / 2), 2 * r, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                    color=color, lw=0, zorder=3, mutation_aspect=1))


def label_end(ax, x, y, text, dx=3, dy=0, ha="left", va="center", color=INK2, **kw):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va, color=color,
                **{"fontsize": 6.8, **kw})


def plain_log(ax, axis="x"):
    f = FuncFormatter(lambda v, _: f"{v:g}")
    (ax.xaxis if axis == "x" else ax.yaxis).set_major_formatter(f)
    (ax.xaxis if axis == "x" else ax.yaxis).set_minor_formatter(NullFormatter())


# ---------------------------------------------------------------- data
E1 = load("e1_power.json")
E2 = load("e2_adc.json")
E3 = load("e3_imu.json")
E5 = load("e5_robustness.json")
E6 = load("e6_reduced.json")
TR = dict(np.load(os.path.join(HERE, "data", "traces.npz")))
MIS = dict(np.load(os.path.join(RES, "e1_mission.npz")))
DEV_SHORT = {"Si: Infineon BSC035N10NS5 (100 V OptiMOS 5)": "Si BSC035N10NS5",
             "Si: TI CSD19531Q5A (100 V NexFET)": "Si CSD19531Q5A",
             "GaN: EPC2218 (100 V eGaN)": "GaN EPC2218", "GaN: EPC2302 (100 V eGaN, PQFN)": "GaN EPC2302"}


# ---------------------------------------------------------------- Fig. 2  power stage (E1)
def fig_power():
    import sys
    sys.path.insert(0, os.path.abspath(os.path.join(RES, "..")))
    from e1_power_stage import GEAR, KT, P_IDLE, R_PH, VDC
    fig, ax = plt.subplots(2, 2, figsize=(W2, 5.0), gridspec_kw=dict(hspace=0.55, wspace=0.42))
    # (a) phase vs battery current over two kicks
    a = ax[0, 0]
    t, tau, qd = MIS["t"], MIS["tau"], MIS["qd"]
    sel = t >= t[-1] - 2 * 2.35
    tt = t[sel] - t[sel][0]
    i_ph = np.abs(tau[sel]) / (GEAR * KT)
    p_bus = np.maximum(tau[sel] * qd[sel], 0) + 1.5 * R_PH * i_ph ** 2 + P_IDLE
    i_bus = p_bus / VDC
    n5 = max(1, int(round(5e-3 / np.median(np.diff(t)))))                       # 5 ms moving average
    sm = lambda v: np.convolve(v, np.ones(n5) / n5, mode="same")                  # noqa: E731
    a.plot(tt, i_ph, color=S[0], lw=0.4, alpha=0.35)                              # raw, incl. encoder chatter
    a.plot(tt, sm(i_ph), color=S[0], lw=1.5)
    a.plot(tt, sm(i_bus), color=S[1], lw=1.5)
    k = np.argmax(i_ph)
    near = np.abs(tt - tt[k]) < 0.05
    ms_above = 1e3 * np.median(np.diff(t)) * np.count_nonzero(i_ph[near] >= 0.9 * i_ph[k])   # time >= 90 % of peak
    a.plot(tt[k], i_ph[k], "o", color=S[0], **MK)
    label_end(a, tt[k], i_ph[k], f"{i_ph[k]:.0f} A peak, end of rewind\n(≥ 90 % of it for {ms_above:.1f} ms)",
              dx=6, ha="left", color=INK)
    a.set(xlabel="Time (s)", ylabel="Current (A)", ylim=(0, 46), xlim=(0, 4.7))
    a.set_yticks([0, 10, 20, 30])
    a.set_title("(a) Phase current vs battery current, two kicks")
    a.legend(handles=[plt.Line2D([], [], color=S[0], lw=1.5, label="Phase-current amplitude (5 ms mean; raw shaded)"),
                      plt.Line2D([], [], color=S[1], lw=1.5,
                                 label=f"Battery current, 48 V bus (mean {i_bus.mean():.2f} A)")],
             loc="upper right", fontsize=6.3)
    # (b) inverter loss vs fsw
    b = ax[0, 1]
    rows = [r for r in E1["rows"] if r["env"].startswith("pool")]
    nudge = {"Si CSD19531Q5A": 5, "Si BSC035N10NS5": -5}
    for c, (name, short) in zip(S, DEV_SHORT.items()):
        rr = sorted([r for r in rows if r["device"] == name], key=lambda r: r["fsw_kHz"])
        x = [r["fsw_kHz"] for r in rr]
        y = [r["p_inv_avg"] for r in rr]
        b.plot(x, y, "-o", color=c, label=short, **MK)
        label_end(b, x[-1], y[-1], short, dx=5, dy=nudge.get(short, 0))
    b.set(xscale="log", yscale="log", xlabel="Switching frequency (kHz)", ylabel="Mean inverter loss (W)",
          xlim=(16, 700), ylim=(0.25, 15))
    plain_log(b, "x")
    plain_log(b, "y")
    b.set_xticks([20, 40, 80, 200])
    b.set_yticks([0.3, 1, 3, 10])
    b.set_title("(b) Inverter loss over the mission, pool water")
    b.legend(loc="lower right", ncol=1, fontsize=6.3)
    # (c) loss composition at 40 kHz
    c_ = ax[1, 0]
    parts = [("cond", "Conduction"), ("sw", "Switching overlap"), ("oss", "Output charge (Qoss)"),
             ("rr", "Reverse recovery (Qrr)"), ("dead", "Dead time"), ("gate", "Gate drive")]
    names = list(DEV_SHORT)
    for yi, name in enumerate(names):
        r = next(r for r in rows if r["device"] == name and r["fsw_kHz"] == 40)
        x0 = 0.0
        for j, (key, _) in enumerate(parts):
            v = r["loss_split"][key]
            if v > 0:
                c_.barh(yi, v, left=x0, height=0.55, color=S[j], edgecolor=SURF, linewidth=1.0)
            x0 += v
        label_end(c_, x0, yi, f"{x0:.2f} W", dx=4, color=INK)
    c_.set_yticks(range(len(names)), [DEV_SHORT[n] for n in names])
    c_.invert_yaxis()
    c_.grid(axis="y", visible=False)
    c_.set(xlabel="Mean inverter loss at 40 kHz (W)", xlim=(0, 3.3))
    c_.set_title("(c) Where the loss goes at 40 kHz")
    c_.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=S[j], label=lbl) for j, (_, lbl) in enumerate(parts)],
              loc="upper center", bbox_to_anchor=(0.4, -0.3), ncol=3, fontsize=6.3, columnspacing=0.8,
              handlelength=1.0)
    # (d) junction rise above ambient by environment, 40 kHz
    d = ax[1, 1]
    envs = [("pool water 27 C, 0.46 m/s", "Pool water, 27 °C"), ("open water 10 C", "Open water, 10 °C"),
            ("bench in still air 35 C", "Bench, still air, 35 °C")]
    amb = {"pool": 27, "open": 10, "bench": 35}
    for j, (name, short) in enumerate(DEV_SHORT.items()):
        for yi, (env, _) in enumerate(envs):
            r = next(r for r in E1["rows"] if r["device"] == name and r["fsw_kHz"] == 40 and r["env"] == env)
            rise = r["tj_max"] - amb[env.split()[0]]
            d.plot(rise, yi + (j - 1.5) * 0.14, "o", color=S[j], **MK)
    caps = [next(r for r in E1["rows"] if r["device"].startswith("GaN: EPC2218") and r["fsw_kHz"] == 40
                 and r["env"] == env)["t_capsule"] for env, _ in envs]
    d.set_yticks(range(3), [f"{e[1]}\ncapsule {cp:.1f} °C" for e, cp in zip(envs, caps)])
    d.grid(axis="y", visible=False)
    d.set(xlabel="Peak junction temperature above ambient (K)", xlim=(0, 36), ylim=(2.5, -0.5))
    d.set_title("(d) Junction heating at 40 kHz by environment")
    d.legend(handles=[plt.Line2D([], [], marker="o", ls="", color=S[j], label=s, **MK)
                      for j, s in enumerate(DEV_SHORT.values())], loc="upper center", bbox_to_anchor=(0.45, -0.3),
             ncol=2, fontsize=6.3)
    save(fig, "fig02_power_stage")


# ---------------------------------------------------------------- Fig. 3  load-cell ADC (E2)
ADC_ORDER = ["Ideal", "HX711 @ 10 SPS", "HX711 @ 80 SPS", "NAU7802 @ 320 SPS", "ADS1220 @ 1000 SPS",
             "ADS1220 @ 1000 SPS + cold zero shift"]


def fig_adc():
    fig = plt.figure(figsize=(W2, 2.55))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.3, 1.05, 0.85], wspace=0.8)
    a, b, c = (fig.add_subplot(gs[0, i]) for i in range(3))
    # (a) traces: last two kicks
    for tag, col, lab in (("ideal", S[0], "Ideal sensor"), ("hx10", S[1], "HX711 @ 10 SPS")):
        t = TR[f"{tag}_t"]
        sel = t >= t[-1] - 2 * 2.35
        tt = t[sel] - t[sel][0]
        a.plot(tt, TR[f"{tag}_T"][sel], color=col, lw=1.5)
        if tag == "hx10":
            a.plot(tt, TR[f"{tag}_read"][sel], color=col, lw=1.0, ls=(0, (3, 1.5)))
    for yv, txt in ((160, "target 160 N"), (250, "design load 250 N")):
        a.axhline(yv, color=AXIS, lw=0.8, zorder=1)
        label_end(a, 0.05, yv, txt, ha="left", va="bottom", dx=0, dy=1.5, color=INK2)
    a.set(xlabel="Time (s)", ylabel="Cable force (N)", ylim=(0, 400), xlim=(0, 4.7))
    a.set_yticks([0, 50, 100, 150, 200, 250, 300])
    a.set_title("(a) True force vs what the controller reads")
    a.legend(handles=[plt.Line2D([], [], color=S[0], lw=1.5, label="Ideal: true force"),
                      plt.Line2D([], [], color=S[1], lw=1.5, label="HX711 10 SPS: true force"),
                      plt.Line2D([], [], color=S[1], lw=1.0, ls=(0, (3, 1.5)), label="HX711 10 SPS: reading")],
             loc="upper right", fontsize=6.3)
    # (b) converged true peak, mean +/- 95 % CI over 5 seeds
    for yi, case in enumerate(ADC_ORDER):
        m, h = e5("E2", case, "cable_peak")
        col = S[1] if "HX711 @ 10" in case else S[0]
        b.errorbar(m, yi, xerr=h, fmt="o", color=col, ecolor=col, elinewidth=1.0, capsize=0, **MK)
        label_end(b, m + h, yi, f"{m:.0f} ± {h:.0f}", dx=4, color=INK)
    for xv in (160, 250):
        b.axvline(xv, color=AXIS, lw=0.8, zorder=1)
    b.text(160, -0.95, "target", ha="center", fontsize=6.5, color=INK2)
    b.text(250, -0.95, "design load", ha="center", fontsize=6.5, color=INK2)
    b.set_yticks(range(len(ADC_ORDER)), ["Ideal", "HX711, 10 SPS", "HX711, 80 SPS", "NAU7802, 320 SPS",
                                         "ADS1220, 1 kSPS", "ADS1220 + 3 N\ncold zero shift"])
    b.set_ylim(len(ADC_ORDER) - 0.4, -1.3)
    b.grid(axis="y", visible=False)
    b.set(xlabel="True peak cable force (N), mean ± 95 % CI", xlim=(130, 300))
    b.set_title("(b) Converged force, 5 seeds")
    # (c) reduced model vs closed loop
    ai = E6["adc_iteration"]
    xs, ys = [], []
    for name, v in ai.items():
        xs.append(v["closed_loop_peak_N"])
        ys.append(v["predicted_peak_N"])
    lim = (140, 275)
    c.plot(lim, lim, color=AXIS, lw=0.8, zorder=1)
    c.plot(xs, ys, "o", color=S[0], **MK)
    hx = ai["HX711 @ 10 SPS"]
    label_end(c, hx["closed_loop_peak_N"], hx["predicted_peak_N"],
              f"HX711 10 SPS\n{hx['error_pct']:+.1f} %", dx=-4, ha="right", color=INK)
    label_end(c, 150, 165, "all ≥ 80 SPS\nwithin 0.5 %", dx=0, ha="left", va="bottom", color=INK)
    c.set(xlim=lim, ylim=lim, xlabel="Closed-loop MuJoCo (N)", ylabel="Reduced model (N)")
    c.set_xticks([150, 200, 250])
    c.set_yticks([150, 200, 250])
    c.set_title("(c) Reduced model check")
    save(fig, "fig03_loadcell_adc")


# ---------------------------------------------------------------- Fig. 4  ADC lag map for any exoskeleton
def fig_adc_map(device_marks=None):
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.5), gridspec_kw=dict(width_ratios=[1.3, 1.0], wspace=0.55))
    a, b = ax
    pm = E6["adc_pulse_map"]
    order = ["HX711 @ 10 SPS", "HX711 @ 80 SPS", "NAU7802 @ 320 SPS", "ADS1220 @ 1000 SPS",
             "ADS1220 @ 2000 SPS (turbo)", "ADS131M04 @ 4000 SPS"]
    short = {"HX711 @ 10 SPS": "HX711 10 SPS", "HX711 @ 80 SPS": "HX711 80 SPS", "NAU7802 @ 320 SPS": "NAU7802 320",
             "ADS1220 @ 1000 SPS": "ADS1220 1k", "ADS1220 @ 2000 SPS (turbo)": "ADS1220 2k",
             "ADS131M04 @ 4000 SPS": "ADS131M04 4k"}
    for c, name in zip(S, order):
        x = pm[name]["rise_s"]
        y = 100 * (1 - np.array(pm[name]["reading_over_peak"]))
        a.plot(x, y, "-o", color=c, label=short[name], **MK)
    # device marks at each class's full (0-100 %) pulse rise, E7; (label, x, label height %, side)
    for name, x, yl, ha in device_marks or []:
        a.axvline(x, color=INK2, lw=0.8, ls=(0, (1, 1.5)), zorder=1)
        a.text(x * (1.04 if ha == "left" else 0.96), yl, name, ha=ha, va="top", fontsize=6.0, color=INK,
               bbox=dict(boxstyle="square,pad=0.15", fc=SURF, ec="none"))
    a.set(xscale="log", xlabel="Assist-pulse rise time, 0–100 % (s)", ylabel="Peak under-read (%)", ylim=(0, 100),
          xlim=(0.045, 1.1))
    plain_log(a, "x")
    a.set_xticks([0.05, 0.1, 0.2, 0.5, 1.0])
    a.set_title("(a) How much of a force peak each ADC misses")
    a.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), fontsize=6.2, ncol=3, columnspacing=1.0)
    fl = E6["force_loop_delay"]
    fmt = lambda v: f"{v:.2f}" if v < 1 else (f"{v:.1f}" if v < 10 else f"{v:.0f}")   # noqa: E731
    for yi, name in enumerate(order):
        v = fl[name]["fc_max_20deg_Hz"]
        hbar(b, yi, 0.1, v, 0.5, S[0], round_end=False)
        label_end(b, v, yi, f"{fmt(fl[name]['delay_ms'])} ms → {fmt(v)} Hz", dx=4, color=INK)
    b.set_xscale("log")
    plain_log(b, "x")
    b.set_yticks(range(len(order)), [short[n] for n in order])
    b.set_ylim(len(order) - 0.5, -0.5)
    b.grid(axis="y", visible=False)
    b.set(xlim=(0.1, 3000), xlabel="Max force-loop crossover for ≤ 20° phase loss (Hz)")
    b.set_title("(b) Latency budget for feedback force control")
    save(fig, "fig04_adc_map")


# ---------------------------------------------------------------- Fig. 5  IMU (E3)
def fig_imu():
    fig, ax = plt.subplots(1, 3, figsize=(W2, 2.3), gridspec_kw=dict(width_ratios=[1.4, 1, 1], wspace=0.5))
    a, b, c = ax
    for col, imu in ((S[0], "TDK ICM-42688-P"), (S[1], "TDK MPU-6050 (legacy hobby part)")):
        rows = sorted([r for r in E3 if r.get("imu") == imu and r.get("tau") and not r.get("cold")
                       and not r.get("soft_tissue")], key=lambda r: r["tau"])
        a.plot([r["tau"] for r in rows], [r["knee_err_rms"] for r in rows], "-o", color=col,
               lw=2.5 if col == S[0] else 1.2, label=imu.replace("TDK ", "").replace(" (legacy hobby part)", ""), **MK)
    others = [r for r in E3 if r.get("tau") == 0.5 and r.get("imu") and not r.get("cold") and not r.get("soft_tissue")]
    lo, hi = min(r["knee_err_rms"] for r in others), max(r["knee_err_rms"] for r in others)
    label_end(a, 0.5, others[0]["knee_err_rms"], f"all {len(others)} IMUs at τ = 0.5 s:\n" +
              (f"{lo:.3f}°" if round(lo, 3) == round(hi, 3) else f"{lo:.3f}–{hi:.3f}°"),
              dx=4, dy=10, ha="left", va="bottom", color=INK)
    a.set(xscale="log", xlabel="Fusion time constant τ (s)", ylabel="Knee-angle RMS error (°)", ylim=(0, 3.2))
    plain_log(a, "x")
    a.set_xticks([0.1, 0.25, 0.5, 1, 2])
    a.set_title("(a) Error vs filter, not vs chip")
    a.legend(loc="upper right", fontsize=6.3)
    cases = [("ICM-42688-P tau 0.5 s", "Rigid mount"), ("ICM-42688-P tau 0.5 s + soft tissue", "5° soft-tissue\nerror")]
    for ax_, key, xl, fmt in ((b, "trig_phase_sd", "Trigger spread (% of kick, SD)", "{:.2f}"),
                              (c, "exo_peak", "Peak assist torque (N·m/kg)", "{:.3f}")):
        for yi, (case, lbl) in enumerate(cases):
            m, h = e5("E3", case, key)
            col = S[1] if yi else S[0]
            seeds = [r[key] for r in E5["rows"] if r["case"] == case]
            ax_.plot(seeds, [yi + 0.22] * len(seeds), "o", ls="", color=col, markersize=3.2,
                     markerfacecolor=SURF, markeredgewidth=0.9)                     # individual seeds
            ax_.errorbar(m, yi, xerr=h, fmt="o", color=col, ecolor=col, elinewidth=1.0, **MK)
            label_end(ax_, m, yi, fmt.format(m), dx=0, dy=6, ha="center", va="bottom", color=INK)
        ax_.set_yticks([0, 1], [c_[1] for c_ in cases])
        ax_.set_ylim(1.6, -0.6)
        ax_.grid(axis="y", visible=False)
        ax_.set_xlabel(xl + "\nmean ± 95 % CI (filled), seeds (open)")
    b.set_xlim(-0.5, 14)
    c.set_xlim(0.15, 0.23)
    b.set_title("(b) Mounting error: timing")
    c.set_title("(c) Mounting error: torque")
    save(fig, "fig05_imu")


# ---------------------------------------------------------------- Fig. 6  encoder (E4)
def fig_encoder():
    fig, ax = plt.subplots(1, 2, figsize=(W2 * 0.72, 2.3), gridspec_kw=dict(wspace=0.45))
    a, b = ax
    bits = [8, 10, 12, 14]
    # added chatter in quadrature, per seed (independent noise adds as RMS, which is what the E6 law predicts)
    from scipy import stats
    rows = E5["rows"]
    ref = {r["seed"]: r["torque_chatter_Nm"] for r in rows if r["case"] == "24-bit"}
    m = []
    for k in bits:
        q = np.array([np.sqrt(max(0.0, r["torque_chatter_Nm"] ** 2 - ref[r["seed"]] ** 2))
                      for r in rows if r["case"] == f"{k}-bit"])
        m.append((q.mean(), stats.t.ppf(0.975, len(q) - 1) * q.std(ddof=1) / np.sqrt(len(q))))
    a.errorbar(bits, [v[0] for v in m], yerr=[v[1] for v in m], fmt="o", color=S[0], ecolor=S[0], elinewidth=1.0,
               label="MuJoCo closed loop (5 seeds)", **MK)
    law = E6["encoder"]
    lb = sorted(int(k) for k in law)
    a.plot(lb, [law[str(k)]["predicted_Nm"] for k in lb], color=S[1], lw=1.5, label="Noise law (E6)")
    a.set(yscale="log", xlabel="Encoder resolution (bits per rotor turn)", ylabel="Added torque chatter (N·m RMS)",
          ylim=(0.001, 4), xlim=(7, 19))
    plain_log(a, "y")
    a.set_xticks(bits + [18])
    a.set_title("(a) Chatter added by quantisation")
    a.legend(loc="upper right", fontsize=6.3)
    ref, _ = e5("E4", "24-bit", "energy_Wh_per_min")
    for k in bits:
        mm, h = e5("E4", f"{k}-bit", "diff_energy_Wh_per_min")
        pct, hp = 100 * mm / ref, 100 * h / ref
        b.errorbar(k, pct, yerr=hp, fmt="o", color=S[0], ecolor=S[0], elinewidth=1.0, **MK)
        label_end(b, k, pct, f"{pct:+.1f} %" if abs(pct) >= 0.05 else "0.0 %", dx=0, dy=7, ha="center",
                  va="bottom", color=INK)
    b.axhline(0, color=AXIS, lw=0.8)
    b.set(xlabel="Encoder resolution (bits)", ylabel="Extra motor energy vs 24-bit (%)", ylim=(-2, 18),
          xlim=(7, 15))
    b.set_xticks(bits)
    b.set_title("(b) Energy cost")
    save(fig, "fig06_encoder")


# ---------------------------------------------------------------- Fig. 7  water-load robustness (E5)
WATER = [(1.0, 1.0), (0.75, 1.0), (0.5, 1.0), (1.0, 0.65), (0.75, 0.65), (0.5, 0.65)]


def fig_water():
    """x = drag-coefficient scale; one line per added-mass scale (colour); 3 seeds, mean +/- 95 % CI."""
    from scipy import stats
    fig, ax = plt.subplots(1, 4, figsize=(W2, 2.3), gridspec_kw=dict(wspace=0.65))
    drags = [1.0, 0.75, 0.5]
    added = [(1.0, S[0], "Added mass × 1"), (0.65, S[1], "Added mass × 0.65")]
    rows = E5["rows"]

    def ci(v):
        v = np.asarray(v, float)
        return v.mean(), stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))

    def per_seed(drag, am, suffix, key):
        w = f"drag x{drag}, added mass x{am}"
        return {r["seed"]: r[key] for r in rows if r["case"] == w + suffix}

    def draw(ax_, fn):
        for j, (am, col, lbl) in enumerate(added):
            pts = [ci(fn(dg, am)) for dg in drags]
            xs = np.arange(len(drags)) + (j - 0.5) * 0.12
            ax_.errorbar(xs, [p[0] for p in pts], yerr=[p[1] for p in pts], fmt="-o", color=col, ecolor=col,
                         elinewidth=1.0, label=lbl, **MK)

    a, b, c, d = ax
    draw(a, lambda dg, am: list(per_seed(dg, am, " | no exo", "muscle_peak").values()))
    a.set(ylabel="Peak knee-extensor demand,\nno exo (N·m)", ylim=(0, 55))
    a.set_title("(a) Water load")
    a.legend(loc="lower left", fontsize=6.2)

    def offload(dg, am):
        ne, on = per_seed(dg, am, " | no exo", "muscle_peak"), per_seed(dg, am, " | assist, ideal", "muscle_peak")
        return [100 * (on[s] / ne[s] - 1) for s in on]
    draw(b, offload)
    b.set(ylabel="Peak demand change\nwith exo (%)", ylim=(-30, 0))
    b.set_title("(b) Offload")

    def overshoot(dg, am):
        hx, idl = per_seed(dg, am, " | assist, HX711 @ 10 SPS", "cable_peak"), per_seed(dg, am, " | assist, ideal", "cable_peak")
        return [100 * (hx[s] / idl[s] - 1) for s in hx]
    draw(c, overshoot)
    c.set(ylabel="HX711 10 SPS force\novershoot vs ideal (%)", ylim=(0, 90))
    c.set_title("(c) ADC force error")
    draw(d, lambda dg, am: list(per_seed(dg, am, " | assist, ideal", "i_peak").values()))
    d.set(ylabel="Peak phase current (A)", ylim=(0, 36))
    d.set_title("(d) Drive sizing")
    for ax_ in ax:
        ax_.set_xticks(range(len(drags)), [f"× {v:g}" for v in drags])
        ax_.set_xlim(-0.4, len(drags) - 0.6)
        ax_.set_xlabel("Drag-coefficient scale")
        ax_.grid(axis="x", visible=False)
    save(fig, "fig07_water_load")


# ---------------------------------------------------------------- Fig. 8  other exoskeleton classes (E7)
def fig_classes():
    ad, pw, en = E7["adc"], E7["power"], E7["encoder"]
    short = {"Underwater knee, cable (this model)": "Underwater knee, cable\n(this model)",
             "Underwater hip, DiveMate class": "Underwater hip\n(DiveMate class)",
             "Land ankle, ExoBoot class": "Land ankle\n(ExoBoot class)",
             "Land knee QDD, AK80-9 (squat)": "Land knee QDD\n(AK80-9, squat)",
             "Soft exosuit, ankle cable": "Soft exosuit,\nankle cable",
             "Soft exosuit, hip-extension cable": "Soft exosuit,\nhip cable"}
    fig, ax = plt.subplots(1, 3, figsize=(W2, 2.9), gridspec_kw=dict(width_ratios=[1.25, 1.0, 1.0], wspace=0.55))
    a, b, c = ax
    # (a) under-read of three ADCs at each class's pulse; filled = class uses a load cell in its force loop
    names = list(ad)
    for j, (adc, lbl) in enumerate((("HX711 @ 80 SPS", "HX711 80 SPS"), ("NAU7802 @ 320 SPS", "NAU7802 320 SPS"),
                                    ("ADS1220 @ 1000 SPS", "ADS1220 1 kSPS"))):
        for yi, n in enumerate(names):
            v = ad[n]["under_read_pct"][adc]
            filled = ad[n]["load_cell"]
            a.plot(max(v, 0.01), yi + (j - 1) * 0.2, "o", color=S[j], markersize=5.2, markeredgewidth=1.0,
                   markeredgecolor=S[j] if not filled else SURF, markerfacecolor=S[j] if filled else SURF,
                   label=lbl if yi == 0 else None)
    a.set_xscale("log")
    plain_log(a, "x")
    a.set(xlim=(0.008, 100), xlabel="Peak under-read (%), log scale\nfilled: class uses a load cell; open: hypothetical")
    a.set_xticks([0.01, 0.1, 1, 10, 100])
    a.axvline(2, color=AXIS, lw=0.8, zorder=1)
    a.text(2, -0.75, "2 %", ha="center", fontsize=6.3, color=INK2)
    a.set_yticks(range(len(names)), [short[n] for n in names], fontsize=6.3)
    a.set_ylim(len(names) - 0.5, -1.0)
    a.grid(axis="y", visible=False)
    a.set_title("(a) ADC under-read at each class's pulse")
    a.legend(loc="upper center", bbox_to_anchor=(0.4, -0.25), ncol=3, fontsize=6.0, columnspacing=0.6,
             handletextpad=0.2)
    # (b) inverter loss Si 20 kHz vs GaN 40 kHz; underwater knee shows real (filled) and synthetic (open)
    rows = [("Underwater knee, cable (this model)", "real"), ("Underwater knee, cable (this model)", "synthetic"),
            ("Underwater hip, DiveMate class", "synthetic"), ("Land knee QDD, AK80-9 (squat)", "synthetic")]
    lbls = ["Underwater knee\n(real mission)", "Underwater knee\n(synthetic check)", "Underwater hip\n(DiveMate class)",
            "Land knee QDD\n(AK80-9, squat)"]
    for yi, (n, kind) in enumerate(rows):
        p = pw[n][kind]
        b.plot([p["p_inv_GaN_40k"], p["p_inv_Si_20k"]], [yi, yi], color=AXIS, lw=1.5, zorder=1)
        b.plot(p["p_inv_Si_20k"], yi, "o", color=S[0], **MK)
        b.plot(p["p_inv_GaN_40k"], yi, "o", color=S[2], **MK)
        label_end(b, p["p_inv_Si_20k"], yi, f"−{p['inv_saving_W']:.2f} W", dx=6, color=INK)
    b.set_yticks(range(len(rows)), lbls, fontsize=6.3)
    b.set_ylim(len(rows) - 0.5, -0.5)
    b.grid(axis="y", visible=False)
    b.set(xlim=(0, 1.8), xlabel="Mean inverter loss (W)")
    b.set_title("(b) GaN saving, law-derived")
    b.legend(handles=[plt.Line2D([], [], marker="o", ls="", color=S[0], label="Si BSC035N10NS5, 20 kHz", **MK),
                      plt.Line2D([], [], marker="o", ls="", color=S[2], label="GaN EPC2218, 40 kHz", **MK)],
             loc="upper center", bbox_to_anchor=(0.3, -0.25), ncol=1, fontsize=6.0)
    # (c) encoder chatter vs gear ratio at fixed loop bandwidth (Sim D rotor), class points at their own Jr
    for j, bits in enumerate(("12", "14", "16")):
        v = en["vs_gear"][bits]
        c.plot(v["gear"], v["chatter_Nm"], color=S[j], lw=1.5, label=f"{bits}-bit")
    for n, r in en["classes"].items():
        c.plot(r["gear"], r["chatter_Nm"], "o", color=INK2, markersize=4.5, markeredgecolor=SURF, markeredgewidth=0.8)
        label_end(c, r["gear"], r["chatter_Nm"], {"Underwater knee, cable (this model)": "knee, this model (14-bit)",
                  "Land knee QDD, AK80-9": "AK80-9 (16-bit)", "Land hip QDD, M-BLUE (U8-KV100)": "M-BLUE (14-bit)"}[n],
                  dx=5, fontsize=5.8, bbox=dict(boxstyle="square,pad=0.1", fc=SURF, ec="none"))
    c.set(xscale="log", yscale="log", xlabel="Gear ratio", ylabel="Added torque chatter (N·m RMS)",
          xlim=(1, 150), ylim=(1e-3, 3))
    plain_log(c, "x")
    plain_log(c, "y")
    c.set_xticks([1, 3, 10, 30, 100])
    c.set_title("(c) Encoder chatter vs gear ratio")
    c.legend(loc="upper left", fontsize=6.2)
    save(fig, "fig08_other_classes")


E7 = load("e7_classes.json")
MARKS = [("Soft exosuit\n(ankle, hip)", E7["adc"]["Soft exosuit, ankle cable"]["rise_total_s"], 62, "left"),
         ("Land ankle\n(ExoBoot)", E7["adc"]["Land ankle, ExoBoot class"]["rise_total_s"], 30, "left"),
         ("Underwater knee\n(this model)", E7["adc"]["Underwater knee, cable (this model)"]["rise_total_s"], 98, "right"),
         ("Underwater hip\n(DiveMate)", E7["adc"]["Underwater hip, DiveMate class"]["rise_total_s"], 14, "right")]


if __name__ == "__main__":
    fig_classes()
    fig_power()
    fig_adc()
    fig_adc_map(MARKS)
    fig_imu()
    fig_encoder()
    fig_water()
