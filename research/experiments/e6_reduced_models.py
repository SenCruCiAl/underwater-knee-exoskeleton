"""
E6: reduced-order laws for the sensing chain, checked against the full MuJoCo experiments, so the E2 and E4
findings can be carried to other exoskeletons without a full model of each.

(a) ADC lag under the paper's force iteration (Eq. 4). The controller samples the load cell once per control
    cycle, at the 30 % key point, and drives that single reading to the target. If the cable force keeps its
    shape and only scales in amplitude, the converged true peak for any ADC is
        peak_adc = peak_ideal * r_ideal / r_adc,   r = (ADC reading at the key instant) / (true peak),
    computed offline from ONE ideal-sensor run. The prediction is compared with E2's closed-loop results.
(b) The same filter applied to generic assist pulses (raised-cosine rise and fall) gives the peak under-read
    of each ADC against pulse rise time: a map onto which any device's assist profile can be placed.
(c) Delay budget for feedback force control: the phase lost at crossover f_c is 360 * f_c * delay.
(d) Encoder quantisation: an open-loop noise model (uniform quantisation error -> position error and the
    drive's differentiated, 500 Hz filtered velocity -> Kp and Kd torque -> the E4 chatter metric) is compared
    with E4. The model gives the design law chatter ~ Kd * q_out / dt, with q_out = 2*pi / 2^bits / G.

    python e6_reduced_models.py      (~1 min)  ->  results/e6_reduced.json
"""
import json
import os

import numpy as np

from e2_loadcell_adc import ADCS
from exo_params import GEAR_RATIO, J_ROTOR, POS_BW_HZ
from exp_common import OUT, ProbeSim

DT = 5e-4
E2_CLOSED_LOOP = {"Ideal": 154.2, "HX711 @ 10 SPS": 259.4, "HX711 @ 80 SPS": 157.7, "NAU7802 @ 320 SPS": 154.6,
                  "ADS1220 @ 1000 SPS": 154.0, "ADS1220 @ 2000 SPS (turbo)": 154.0, "ADS131M04 @ 4000 SPS": 154.0}
E4_ADDED_CHATTER = {18: 0.01, 14: 0.03, 12: 0.15, 10: 0.58, 8: 1.67}     # N*m, results/e4_encoder.json


def record_ideal(seconds=120.0, seed=1):
    """True cable tension and the controller's cycle phase p at every physics step (right leg, assist on)."""
    s = ProbeSim(seed=seed)
    s.reset(overrides={"SET_mode_0noexo_1off_2on": 2, "SET_kinematics_0paper_1fixed": 1.0,
                       "SET_Fpk_target_N": 160.0, "SET_assist_onset_shift_pct": 0.0})
    n = int(seconds / s.dt)
    rec = np.empty((n, 3))
    leg = s.legs["R"]
    for k in range(n):
        s.step()
        rec[k] = (s.d.time, leg.T, leg.ctrl.p)
    return rec


def adc_reading(F, odr, order):
    """Offline SincADC: conversions every 1/odr, each a sinc^order average; the reading holds the last one."""
    n = max(1, int(round(1.0 / (odr * DT))))
    k = np.ones(n) / n
    for _ in range(order - 1):
        k = np.convolve(k, np.ones(n) / n)
    y = np.convolve(F, k)[:len(F)]                     # y[i] = filter output using samples up to i
    out = np.zeros_like(F)
    conv_idx = np.arange(len(k) - 1, len(F), n)
    held = np.searchsorted(conv_idx, np.arange(len(F)), side="right") - 1
    ok = held >= 0
    out[ok] = y[conv_idx[held[ok]]]
    return out


def cycles(rec, n_last=20):
    """Per control cycle (trigger to trigger): index of the 30 % key sample and the true-peak index."""
    p = rec[:, 2]
    starts = np.where((p[1:] < p[:-1] - 50) & (p[1:] < 5))[0] + 1        # p resets at each trigger
    out = []
    for a, b in zip(starts[:-1], starts[1:]):
        key = a + np.argmax(p[a:b] >= 30.0)
        out.append((a, b, key))
    return out[-n_last:]


def part_a(rec):
    F = rec[:, 1]
    cyc = cycles(rec)
    peaks = np.array([F[a:b].max() for a, b, _ in cyc])
    res = {}
    cases = {"Ideal": None, **ADCS}
    for name, spec in cases.items():
        rd = F if spec is None else adc_reading(F, spec[0], spec[1])
        r = np.array([rd[key] for _, _, key in cyc]) / peaks
        res[name] = dict(r=float(r.mean()))
    r0 = res["Ideal"]["r"]
    for name, v in res.items():
        v["predicted_peak_N"] = E2_CLOSED_LOOP["Ideal"] * r0 / v["r"]
        v["closed_loop_peak_N"] = E2_CLOSED_LOOP.get(name)
        v["error_pct"] = 100 * (v["predicted_peak_N"] / v["closed_loop_peak_N"] - 1) if v["closed_loop_peak_N"] else None
    # pulse shape of the knee assist, for placing it on the generic map: 10-90 % rise time of the mean pulse
    rise = []
    for a, b, _ in cyc:
        seg = F[a:b]
        i_pk = seg.argmax()
        up = seg[:i_pk + 1]
        t10 = np.argmax(up >= 0.1 * seg.max())
        t90 = np.argmax(up >= 0.9 * seg.max())
        rise.append((t90 - t10) * DT)
    return res, dict(rise_10_90_s=float(np.mean(rise)), cycle_s=float(np.mean([(b - a) * DT for a, b, _ in cyc])),
                     true_peak_raw_N=float(peaks.mean()))


def pulse(t_rise, t_fall, t_flat=0.0, pad=1.0):
    """Raised-cosine assist pulse sampled at 2 kHz: rise, optional flat top, fall."""
    tr, tf, tt = (np.arange(0, x, DT) for x in (t_rise, t_fall, t_flat))
    up = 0.5 - 0.5 * np.cos(np.pi * tr / t_rise)
    down = 0.5 + 0.5 * np.cos(np.pi * tf / t_fall)
    z = np.zeros(int(pad / DT))
    return np.concatenate([z, up, np.ones(len(tt)), down, z]), len(z) + len(up)


def part_b():
    """Peak under-read (reading at the true-peak instant / true peak) vs rise time, for each ADC.
    Phase of the conversion grid is averaged over 20 offsets; fall time = 0.4 x rise (push-off-like)."""
    rises = [0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0]
    out = {}
    for name, (odr, order, _) in ADCS.items():
        row = []
        for tr in rises:
            vals = []
            for off in np.linspace(0, 1.0 / odr, 20, endpoint=False):
                F, i_pk = pulse(tr, 0.4 * tr, pad=1.0 + off)
                rd = adc_reading(F, odr, order)
                vals.append(rd[i_pk] / F.max())
            row.append(float(np.mean(vals)))
        out[name] = dict(rise_s=rises, reading_over_peak=row,
                         delay_ms=1e3 * (order / (2 * odr) + 0.5 / odr))   # group delay + mean hold
    return out


def part_c(adc_map):
    """Max force-loop crossover for <= 20 deg (and 45 deg) phase loss: f_c = loss / (360 * delay)."""
    return {name: dict(delay_ms=v["delay_ms"], fc_max_20deg_Hz=20 / (360 * v["delay_ms"] / 1e3),
                       fc_max_45deg_Hz=45 / (360 * v["delay_ms"] / 1e3)) for name, v in adc_map.items()}


def chatter_metric(tau):
    smooth = np.convolve(tau, np.ones(20) / 20, mode="same")
    return float(np.sqrt(np.mean((tau - smooth)[20:-20] ** 2)))


def quant_chatter(bits, gear, j_rotor, bw_hz, n=200_000, seed=0, j_extra=9e-5):
    """Open-loop noise model of the drive: Kp*(-e) + Kd*(-filtered d(e)/dt), e = uniform quantisation error."""
    j_out = gear ** 2 * j_rotor + j_extra
    wn = 2 * np.pi * bw_hz
    kp, kd = j_out * wn ** 2, 2 * 0.7 * j_out * wn
    q = 2 * np.pi / 2 ** bits / gear
    e = np.random.default_rng(seed).uniform(-q / 2, q / 2, n)
    v = np.diff(e, prepend=0.0) / DT
    a = DT / (DT + 1 / (2 * np.pi * 500.0))
    from scipy.signal import lfilter
    vf = lfilter([a], [1, a - 1], v)
    tau = -kp * e - kd * vf
    return chatter_metric(tau), dict(kp=kp, kd=kd, q_out_rad=q)


def part_d():
    out = {}
    for bits, meas in E4_ADDED_CHATTER.items():
        pred, g = quant_chatter(bits, GEAR_RATIO, J_ROTOR, POS_BW_HZ)
        out[bits] = dict(predicted_Nm=pred, e4_added_Nm=meas, ratio=meas / pred, **g)
    return out


def main():
    rec = record_ideal()
    a, shape = part_a(rec)
    b = part_b()
    c = part_c(b)
    d = part_d()
    json.dump(dict(adc_iteration=a, knee_pulse=shape, adc_pulse_map=b, force_loop_delay=c, encoder=d),
              open(os.path.join(OUT, "e6_reduced.json"), "w"), indent=1, default=float)
    print("knee assist pulse:", {k: round(v, 3) for k, v in shape.items()})
    print("(a) ADC lag under Eq. 4: predicted vs closed-loop true peak")
    for k, v in a.items():
        print(f"   {k:28s} r {v['r']:.3f}  predicted {v['predicted_peak_N']:6.1f} N  closed loop "
              f"{v['closed_loop_peak_N']} N  error {v['error_pct']:+.1f} %")
    print("(c) delay and max crossover (20 / 45 deg phase loss)")
    for k, v in c.items():
        print(f"   {k:28s} {v['delay_ms']:7.1f} ms  {v['fc_max_20deg_Hz']:7.2f} / {v['fc_max_45deg_Hz']:7.2f} Hz")
    print("(d) encoder: predicted vs E4 added chatter")
    for k, v in d.items():
        print(f"   {k:2d} bit  predicted {v['predicted_Nm']:.3f}  E4 {v['e4_added_Nm']:.2f}  ratio {v['ratio']:.2f}")


if __name__ == "__main__":
    main()
