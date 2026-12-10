"""
Closed-loop traces for the paper's time-series panels (the summary panels read the experiment JSON files).

Runs Simulation D twice (ideal load cell; HX711 @ 10 SPS), same seed, and keeps the last 3 kicks of the right
leg: time, true cable tension, the ADC reading the controller saw (recomputed offline from the 2 kHz tension
with the same sinc filter, E6), motor torque and speed.

    python fig_data.py     (~40 s)  ->  data/traces.npz
"""
import os
import sys
from multiprocessing import Pool

import numpy as np

EXP = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "experiments"))
sys.path.insert(0, EXP)

from e2_loadcell_adc import ADCS, CAP_N, UV_PER_N  # noqa: E402
from e6_reduced_models import adc_reading  # noqa: E402
from exp_common import SincADC, run  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "data")


def job(name):
    probe = {}
    if name != "ideal":
        odr, order, nv = ADCS[name]
        probe["adc"] = SincADC(odr, order, noise_N=nv * 1e-3 / UV_PER_N, lsb_N=CAP_N / 2 ** 23)
    s, _ = run(log=True, **probe)
    a = np.array(s.log)
    read = a[:, 3] if name == "ideal" else adc_reading(a[:, 3], *ADCS[name][:2])   # full history, then trim
    keep = a[:, 0] >= a[-1, 0] - 3 * 2.35
    return name, a[keep], read[keep]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with Pool(2) as p:
        res = p.map(job, ["ideal", "HX711 @ 10 SPS"])
    out = {}
    for name, a, read in res:
        tag = "ideal" if name == "ideal" else "hx10"
        out.update({f"{tag}_t": a[:, 0], f"{tag}_T": a[:, 3], f"{tag}_read": read, f"{tag}_tau": a[:, 1],
                    f"{tag}_qd": a[:, 2], f"{tag}_phase": a[:, 4]})
    np.savez(os.path.join(OUT, "traces.npz"), **out)
    print({k: v.shape for k, v in out.items()})
