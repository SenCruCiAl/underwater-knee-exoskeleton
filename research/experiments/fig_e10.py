"""Figures for E10: PI force loop vs converters (A4c) and gyro-trigger timing vs noise density (A4d).

    python fig_e10.py      ->  results/fig_e10_pi_force_loop.png, results/fig_e10_fast_trigger.png
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from exp_common import OUT

r = json.load(open(os.path.join(OUT, "e10_editor_tasks.json")))

# A4c
s = r["A4c"]["summary"]
names = list(s)
fig, ax = plt.subplots(figsize=(7.5, 3.2))
ax.bar(range(len(names)), [s[n]["cable_peak"]["mean"] for n in names],
       yerr=[s[n]["cable_peak"]["ci"] or 0 for n in names], color="#4C72B0", capsize=4)
ax.axhline(160, color="k", ls="--", lw=1, label="target 160 N")
ax.axhline(250, color="#C44E52", ls=":", lw=1, label="design load 250 N")
ax.set_xticks(range(len(names)), [n.replace(" @ ", "\n") for n in names], fontsize=8)
ax.set_ylabel("true peak cable force (N)")
ax.set_title("Continuous PI force loop, mean ± 95 % CI, 3 seeds", fontsize=9)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_e10_pi_force_loop.png"), dpi=200)

# A4d
c = r["A4d"]["cases"]
sweep = sorted((v["gyro_nd"], v["timing_err_rms_ms"]) for k, v in c.items() if k.startswith("sweep"))
chips = [(k, v["gyro_nd"], v["timing_err_rms_ms"]) for k, v in c.items() if not k.startswith("sweep")]
fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.loglog(*zip(*[(n, max(e, 1e-4)) for n, e in sweep]), "o-", color="#4C72B0", label="noise-density sweep")
ax.loglog([nd for _, nd, _ in chips], [max(e, 1e-4) for _, _, e in chips], "s", color="#DD8452",
          label="the five IMUs of E3 (datasheet noise)")
ax.axhline(5.0, color="k", ls="--", lw=1, label="5 ms")
ax.set_xlabel("gyro noise density (°/s/√Hz)")
ax.set_ylabel("trigger timing error, RMS (ms)")
ax.set_title("Gyro-rate threshold trigger (fast event), 20 Hz filter, seed 1", fontsize=9)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_e10_fast_trigger.png"), dpi=200)
print("wrote fig_e10_pi_force_loop.png, fig_e10_fast_trigger.png")
