"""
E2: load-cell bridge ADC (data rate, digital-filter settling, noise) vs the paper's force iteration (Eq. 4),
closed loop in Simulation D. The ADC sees the true cable tension at 2 kHz; each conversion is a sinc^N
average over one conversion period; the 200 Hz controller reads the latest finished conversion.

    python e2_loadcell_adc.py     (~3 min)  ->  results/e2_adc.json
"""
import json
import os

from exp_common import OUT, SincADC, run

# Load cell: Futek LSB210, 100 lb (445 N) capacity, 2 mV/V, 5 V excitation -> 10 mV full scale.
CAP_N, MV_PER_V, VEXC = 445.0, 2.0, 5.0
UV_PER_N = MV_PER_V * VEXC * 1e3 / CAP_N          # ~22.5 uV per newton

# (data rate SPS, filter order = settling in conversions, input-referred RMS noise in nV at gain 128).
# Datasheet values from research_notes/.../electronics_semiconductors.md Sec. 4. HX711: settles in 4
# conversions (400 ms @ 10, 50 ms @ 80 SPS). NAU7802 @ 320 SPS: noise and settling not published ->
# 150 nV @ 80 SPS scaled by sqrt(4), 4-conversion settling assumed. ADS1220: single-cycle settling.
# ADS131M04: sinc3.
ADCS = {
    "HX711 @ 10 SPS": (10, 4, 50),
    "HX711 @ 80 SPS": (80, 4, 90),
    "NAU7802 @ 320 SPS": (320, 4, 300),
    "ADS1220 @ 1000 SPS": (1000, 1, 700),
    "ADS1220 @ 2000 SPS (turbo)": (2000, 1, 820),
    "ADS131M04 @ 4000 SPS": (4000, 3, 1200),
}
COLD_ZERO_SHIFT_N = 0.0004 * CAP_N * 17   # LSB210 zero tempco 0.04 % RO/C x (27 -> 10 C), no re-zeroing


def main():
    rows = []

    def add(name, adc, **extra):
        o = run(adc=adc)[1]
        o.update(case=name, **extra)
        rows.append(o)
        print(f"{name:40s} cable {o['cable_peak']:6.1f} N (sd {o['cable_peak_sd']:4.1f}, rms err {o['cable_err_rms']:5.1f})"
              f"  exo {o['exo_peak']:.3f} N*m/kg @ {o['exo_peak_phase']:.0f}%  keys {[round(x) for x in o['F_keys']]}")

    add("Ideal (Sim D default: instant + 0.5 N noise)", None, odr=None)
    for name, (odr, order, nv) in ADCS.items():
        noise_N = nv * 1e-3 / UV_PER_N
        add(name, SincADC(odr, order, noise_N=noise_N, lsb_N=CAP_N / 2 ** 23), odr=odr, order=order, noise_N=noise_N,
            settle_ms=1e3 * order / odr)
    odr, order, nv = ADCS["ADS1220 @ 1000 SPS"]
    add(f"ADS1220 @ 1000 SPS, +{COLD_ZERO_SHIFT_N:.2f} N cold-water zero shift",
        SincADC(odr, order, noise_N=nv * 1e-3 / UV_PER_N, offset_N=COLD_ZERO_SHIFT_N), odr=odr, offset_N=COLD_ZERO_SHIFT_N)
    json.dump(rows, open(os.path.join(OUT, "e2_adc.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
