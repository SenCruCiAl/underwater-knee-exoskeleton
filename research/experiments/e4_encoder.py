"""
E4: magnetic-encoder resolution vs the motor position loop and the paper's force iteration.
Closed loop in Simulation D: the encoder on the BLDC rotor is quantised to 2^bits counts per turn and the
drive differentiates it (500 Hz filter) for the D term. Everything else is the paper's controller.

    python e4_encoder.py      (~1.5 min)  ->  results/e4_encoder.json
"""
import json
import os

import numpy as np

from exp_common import OUT, run

SECONDS = 60.0
CASES = [("continuous (reference)", 24), ("18-bit (optical / iC-MU class)", 18), ("14-bit (AS5047P, MA730)", 14),
         ("12-bit (AS5600)", 12), ("10-bit", 10), ("8-bit", 8)]


def chatter(log):
    """RMS of motor torque above ~100 Hz (torque minus its 10 ms moving average), last third of the run."""
    tau = np.array([r[1] for r in log[len(log) * 2 // 3:]])
    smooth = np.convolve(tau, np.ones(20) / 20, mode="same")
    return float(np.sqrt(np.mean((tau - smooth)[20:-20] ** 2)))


def main():
    rows = []
    for name, bits in CASES:
        s, o = run(seconds=SECONDS, enc_bits=bits, log=True)
        o.update(case=name, bits=bits, output_lsb_deg=360 / 2 ** bits / 6, torque_chatter_Nm=chatter(s.log))
        rows.append(o)
        print(f"{name:32s} chatter {o['torque_chatter_Nm']:.3f} N*m  cable {o['cable_peak']:.1f} N"
              f"  F_pk at key {o['F_keys'][1]:.1f} N  energy {o['energy_Wh_per_min']:.3f} Wh/min")
    json.dump(rows, open(os.path.join(OUT, "e4_encoder.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
