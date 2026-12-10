"""Figures for E1-E4 from results/*.json  ->  results/fig_e1..e4.png   (python make_figures.py)"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
C = ["#257de0", "#f47230", "#00b894", "#f2a600"]          # categorical slots 1-4, fixed order (validated)
INK, INK2, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "lines.linewidth": 2, "lines.markersize": 6})


def load(name):
    return json.load(open(os.path.join(R, name)))


def label_end(ax, x, y, text, color):
    ax.annotate(text, (x, y), xytext=(4, 0), textcoords="offset points", va="center", fontsize=8, color=INK)


def e1():
    d = load("e1_power.json")
    m = dict(np.load(os.path.join(R, "e1_mission.npz")))
    rows = d["rows"]
    devs = list(dict.fromkeys(r["device"] for r in rows))
    fig, ax = plt.subplots(2, 2, figsize=(10, 7))
    kt = d["mission"]["kt"]
    t, i = m["t"] - m["t"][0], np.abs(m["tau"]) / (6 * kt)
    sel = t < 2 * 2.33
    ax[0, 0].plot(t[sel], i[sel], color=C[0], lw=0.6, alpha=0.35, label="2 kHz (200 Hz command steps visible)")
    ax[0, 0].plot(t[sel], np.convolve(i, np.ones(20) / 20, mode="same")[sel], color=C[0], label="10 ms average")
    ax[0, 0].axhline(10, color=INK2, lw=1, ls="--")
    ax[0, 0].text(3.65, 10.8, "hardware plan:\ndriver >= 10 A peak", fontsize=8, color=INK2)
    ax[0, 0].legend(fontsize=7, frameon=False, loc="upper center")
    ax[0, 0].set(title="(a) Phase-current amplitude over two kicks (Sim D mission)", xlabel="time (s)",
                 ylabel="phase current amplitude (A)")
    for k, dev in enumerate(devs):
        rr = [r for r in rows if r["device"] == dev and r["env"].startswith("pool")]
        f = [r["fsw_kHz"] for r in rr]
        short = dev.split(" (")[0]
        ax[0, 1].plot(f, [r["p_inv_avg"] for r in rr], "-o", color=C[k], label=short)
        ax[1, 0].plot(f, [r["p_batt_avg"] for r in rr], "-o", color=C[k], label=short)
        ra = [r for r in rows if r["device"] == dev and r["env"].startswith("bench")]
        ax[1, 1].plot(f, [r["tj_max"] for r in ra], "-o", color=C[k], label=short)
    ax[0, 1].set(title="(b) Mean inverter loss (pool)", xlabel="switching frequency (kHz)", ylabel="W", xscale="log")
    ax[1, 0].set(title="(c) Mean battery power incl. motor ripple loss (pool)", xlabel="switching frequency (kHz)",
                 ylabel="W", xscale="log")
    ax[1, 1].set(title="(d) Peak junction temperature, bench in still air 35 C", xlabel="switching frequency (kHz)",
                 ylabel="deg C", xscale="log")
    for a in (ax[0, 1], ax[1, 0], ax[1, 1]):
        a.set_xticks([20, 40, 80, 100, 200], ["20", "40", "80", "100", "200"])
        a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        a.legend(fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(R, "fig_e1_power_stage.png"), dpi=160)


def e2():
    rows = load("e2_adc.json")
    names = [r["case"].replace(" (Sim D default: instant + 0.5 N noise)", "").replace(", +", "\n+") for r in rows]
    y = np.arange(len(rows))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
    ax[0].barh(y, [r["cable_peak"] for r in rows], xerr=[r["cable_peak_sd"] for r in rows], color=C[0], height=0.6,
               error_kw=dict(ecolor=INK2, lw=1))
    ax[0].axvline(160, color=INK2, ls="--", lw=1)
    ax[0].axvline(250, color=INK2, ls=":", lw=1)
    ax[0].text(252, len(rows) - 0.6, "250 N design load", fontsize=7, color=INK2)
    ax[0].set(title="(a) True peak cable force, mean +/- SD over 20 kicks", xlabel="N (dashed: 160 N target)",
              xlim=(0, 340))
    ax[1].barh(y, [r["exo_peak"] for r in rows], color=C[1], height=0.6)
    ax[1].axvline(0.205, color=INK2, ls="--", lw=1)
    ax[1].set(title="(b) Peak assist torque", xlabel="N*m/kg (dashed: paper 0.205)")
    for k, r in enumerate(rows):
        ax[0].text(r["cable_peak"] + r["cable_peak_sd"] + 4, k, f"{r['cable_peak']:.0f}", va="center", fontsize=8, color=INK)
        ax[1].text(r["exo_peak"] + 0.004, k, f"{r['exo_peak']:.3f}", va="center", fontsize=8, color=INK)
    for a in ax:
        a.grid(axis="y", visible=False)
    ax[0].set_yticks(y, names, fontsize=8)
    ax[0].invert_yaxis()
    fig.tight_layout()
    fig.savefig(os.path.join(R, "fig_e2_loadcell_adc.png"), dpi=160)


def e3():
    rows = load("e3_imu.json")
    fig, ax = plt.subplots(1, 3, figsize=(12, 4))
    for k, name in enumerate(("TDK ICM-42688-P", "TDK MPU-6050 (legacy hobby part)")):
        rr = sorted([r for r in rows if r.get("imu") == name and not r.get("cold")], key=lambda r: r["tau"])
        tau = [r["tau"] for r in rr]
        ax[0].plot(tau, [r["knee_err_rms"] for r in rr], "-o", color=C[k], label=name)
        ax[1].plot(tau, [r["trig_phase_median"] for r in rr], "-o", color=C[k], label=name)
        ax[2].plot(tau, [r["exo_peak"] for r in rr], "-o", color=C[k], label=name)
    base = rows[0]
    ax[1].axhline(base["trig_phase_median"], color=INK2, ls="--", lw=1)
    ax[2].axhline(base["exo_peak"], color=INK2, ls="--", lw=1)
    ax[0].set(title="(a) Knee-angle error, two IMUs (lines overlap)", xlabel="complementary-filter time constant (s)",
              ylabel="RMS error (deg)", xscale="log", ylim=(0, 3.2))
    ax[1].set(title="(b) Trigger point (dashed: Sim D default)", xlabel="time constant (s)",
              ylabel="% of previous kick", xscale="log", ylim=(85, 95))
    ax[2].set(title="(c) Peak assist torque (dashed: Sim D default)", xlabel="time constant (s)",
              ylabel="N*m/kg", xscale="log", ylim=(0.15, 0.25))
    for a in ax:
        a.set_xticks([0.1, 0.25, 0.5, 1, 2], ["0.1", "0.25", "0.5", "1", "2"])
        a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        a.legend(fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(R, "fig_e3_imu_trigger.png"), dpi=160)


def e4():
    rows = load("e4_encoder.json")
    ref = rows[0]["torque_chatter_Nm"]
    rr = rows[1:]
    bits = [r["bits"] for r in rr]
    added = [np.sqrt(max(0.0, r["torque_chatter_Nm"] ** 2 - ref ** 2)) for r in rr]
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
    ax[0].plot(bits, added, "-o", color=C[0])
    ax[1].plot(bits, [r["energy_Wh_per_min"] for r in rr], "-o", color=C[1])
    for b, a in zip(bits, added):
        ax[0].annotate(f"{a:.2f}", (b, a), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=8)
    ax[0].set(title="(a) Motor-torque chatter added by quantisation", xlabel="encoder bits per rotor turn",
              ylabel="RMS N*m above 100 Hz")
    ax[1].set(title="(b) Battery energy use (one side)", xlabel="encoder bits per rotor turn", ylabel="Wh/min")
    for a in ax:
        a.invert_xaxis()
    fig.tight_layout()
    fig.savefig(os.path.join(R, "fig_e4_encoder.png"), dpi=160)


if __name__ == "__main__":
    for f in (e1, e2, e3, e4):
        if all(os.path.exists(os.path.join(R, n)) for n in {"e1": ["e1_power.json"], "e2": ["e2_adc.json"],
                                                                  "e3": ["e3_imu.json"], "e4": ["e4_encoder.json"]}[f.__name__]):
            f()
            print("wrote", f.__name__)
