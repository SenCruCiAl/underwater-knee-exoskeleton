"""Fig. 1: the simulated device (MuJoCo render, Sim D) and the electronic chain each experiment probes.
    python make_fig01.py   ->  fig01_system.{svg,pdf,png}"""
import os

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from make_paper_figures import AXIS, HERE, INK, INK2, S, SURF, W2, save

REN = os.path.join(HERE, "..", "renders", "simD_baseline_key.png")

fig = plt.figure(figsize=(W2, 2.85))
a = fig.add_axes([0.0, 0.02, 0.40, 0.9])
a.imshow(mpimg.imread(REN))
a.set_axis_off()
a.set_title("(a) Simulation D, peak of a steady-state kick", fontsize=8, loc="left")

b = fig.add_axes([0.42, 0.0, 0.58, 0.95])
b.set_xlim(0, 10)
b.set_ylim(0, 6.2)
b.set_axis_off()
b.set_title("(b) Electronic chain and the experiment that probes each part", fontsize=8, loc="left")


def box(x, y, w, h, text, tag=None, col=AXIS):
    b.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=SURF, ec=col, lw=1.0))
    b.text(x + w / 2, y + h / 2 + (0.12 if tag else 0), text, ha="center", va="center", fontsize=6.3, color=INK)
    if tag:
        b.text(x + w / 2, y + 0.16, tag, ha="center", va="center", fontsize=6.0, color=col, weight="bold")


def arrow(p, q):
    b.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=7, color=INK2, lw=0.8))


# actuation path (top row)
box(0.1, 4.4, 1.6, 1.1, "Battery\n48 V, 124.8 Wh")
box(2.1, 4.4, 1.9, 1.1, "3-phase inverter\nSi or GaN FETs", "E1", S[0])
box(4.4, 4.4, 1.7, 1.1, "BLDC + 6:1 gear\nspool", None)
box(6.5, 4.4, 1.6, 1.1, "Bowden cable\nto knee", None)
box(8.4, 4.4, 1.5, 1.1, "Knee joint\n(water load)", "E5", S[4])
for x0, x1 in ((1.7, 2.1), (4.0, 4.4), (6.1, 6.5), (8.1, 8.4)):
    arrow((x0, 4.95), (x1, 4.95))
# controller (middle)
box(3.3, 2.25, 3.4, 1.15, "MCU: 200 Hz assist control\n(trigger + Eq. 1–4 force iteration)")
arrow((3.6, 3.4), (3.05, 4.4))                  # MCU -> inverter (current command)
# sensors (bottom row)
box(0.1, 0.2, 2.9, 1.25, "Load cell + ΔΣ ADC\nHX711 · NAU7802 · ADS1220", "E2", S[1])
box(3.55, 0.2, 2.9, 1.25, "Thigh/shank IMUs + fusion\nICM-42688-P · MPU-6050 …", "E3", S[2])
box(7.0, 0.2, 2.9, 1.25, "Rotor encoder → drive\nposition loop, 8–24 bit", "E4", S[3])
arrow((1.55, 1.45), (3.7, 2.25))
arrow((5.0, 1.45), (5.0, 2.25))
arrow((8.45, 1.45), (6.3, 2.25))
b.text(7.0, 3.3, "E5: seeds and water-load bands\nE6: reduced-order law per link\nE7: laws applied to other\n      exoskeleton classes",
       fontsize=6.0, color=INK2, va="top")
save(fig, "fig01_system")
