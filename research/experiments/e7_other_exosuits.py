"""
E7: the E1/E2/E4 findings carried to other exoskeleton classes through the reduced-order laws (E6) and the
E1 inverter model. No MuJoCo model of these devices exists here, so every number is LAW-DERIVED, not a
closed-loop simulation, and rests on the class parameters in paper/validation/device_classes.json
(tag: datasheet / paper / estimate). Values marked EST below are my estimates where the sources are silent.

(a) ADC lag: each class's published assist timing gives a pulse rise and fall; the E6 sinc filter gives the
    peak under-read of each load-cell ADC, and the lowest output data rate that keeps it under 2 %.
(b) Power stage: a synthetic mission (raised-cosine assist torque, sinusoidal joint speed) for each class
    with a published bus voltage, gear ratio and speed constant runs through the E1 loss model (Si at 20 kHz,
    GaN at 40 kHz, as in E5). The same synthetic recipe on Simulation D's own numbers is checked against the
    real mission (E1) to show what the synthetic profile misses.
(c) Encoder: the E6 noise law, calibrated on E5, for classes with a published gear ratio and rotor inertia,
    at the Sim D position-loop bandwidth and sample time (an assumption: none of these classes publishes a
    position-loop bandwidth).

    python e7_other_exosuits.py      (~1 min)  ->  results/e7_classes.json
"""
import json
import os

import numpy as np

import e1_power_stage as e1
from e2_loadcell_adc import ADCS
from e6_reduced_models import DT, adc_reading, quant_chatter
from exo_params import GEAR_RATIO, J_ROTOR, POS_BW_HZ
from exp_common import OUT

RC_10_90 = (np.arccos(-0.8) - np.arccos(0.8)) / np.pi     # 10-90 % share of a raised-cosine edge (0.590)
STRIDE_EST = 1.1                                           # s, EST: walking at ~1.25 m/s

# Assist pulse per class: total rise and fall of the force/torque pulse (s), uses_load_cell, source note
PULSES = {
    "Underwater knee, cable (this model)": dict(rise=None, fall=None, load_cell=True,
                                                note="measured in Sim D (E6)"),
    "Underwater hip, DiveMate class": dict(rise=0.60 * 1.59, fall=0.30 * 1.59, load_cell=False,
                                           note="paper timing 10/60/0/30 % of cycle; cycle 1.59 s EST"),
    "Land ankle, ExoBoot class": dict(rise=0.51 * 0.62 * STRIDE_EST, fall=0.16 * 0.62 * STRIDE_EST,
                                      load_cell=False,
                                      note="paper: 33 -> 84 % stance, toe-off 62 % stride; stride EST"),
    "Land knee QDD, AK80-9 (squat)": dict(rise=0.40 * 3.0, fall=0.30 * 3.0, load_cell=False,
                                          note="paper: peak at 60 % of squat; onset/end and 3 s cycle EST"),
    "Soft exosuit, ankle cable": dict(rise=0.075 * STRIDE_EST, fall=0.08 * STRIDE_EST, load_cell=True,
                                      note="paper: onset ~45 % GC, 13.75-22.5 % GC duration; peak EST"),
    "Soft exosuit, hip-extension cable": dict(rise=0.07 * STRIDE_EST, fall=0.06 * STRIDE_EST, load_cell=True,
                                              note="paper: 0/7/28/34 % of cycle; stride EST"),
}
ODR_SWEEP = [10, 20, 40, 80, 160, 320, 640, 1000, 2000, 4000]


def pulse_shape(rise, fall, pad=1.0):
    up = 0.5 - 0.5 * np.cos(np.pi * np.arange(0, rise, DT) / rise)
    down = 0.5 + 0.5 * np.cos(np.pi * np.arange(0, fall, DT) / fall)
    z = np.zeros(int(pad / DT))
    return np.concatenate([z, up, down, z]), len(z) + len(up) - 1


def under_read(rise, fall, odr, order):
    vals = []
    for off in np.linspace(0, 1.0 / odr, 20, endpoint=False):           # conversion-grid phase, averaged
        F, i_pk = pulse_shape(rise, fall, pad=1.0 + off)
        vals.append(1 - adc_reading(F, odr, order)[i_pk] / F[i_pk])
    return 100 * float(np.mean(vals))


def part_a(e6):
    knee = e6["knee_pulse"]
    out = {}
    for name, p in PULSES.items():
        rise = p["rise"] or knee["rise_10_90_s"] / RC_10_90                 # knee: total rise from its 10-90 %
        fall = p["fall"] or 0.4 * rise                                      # knee fall: E6 map convention
        row = dict(rise_total_s=rise, rise_10_90_s=rise * RC_10_90, fall_s=fall, load_cell=p["load_cell"],
                   note=p["note"], under_read_pct={n: under_read(rise, fall, *ADCS[n][:2]) for n in ADCS})
        for order in (3, 4):
            ok = [f for f in ODR_SWEEP if under_read(rise, fall, f, order) <= 2.0]
            row[f"min_odr_sinc{order}_2pct"] = ok[0] if ok else None
        out[name] = row
    return out


# Power-stage classes: bus V, gear, no-load OUTPUT speed (rad/s), output-side motor constant Km^2 ((N*m)^2/W),
# pole pairs, phase L (H), peak assist torque (N*m), cycle (s), pulse rise/fall (s), joint speed amplitude (rad/s)
KM2_AK80 = 9 ** 2 * (0.095 / np.sqrt(0.160)) ** 2     # datasheet Kt 0.095 N*m/A, R 0.160 ohm ph-ph -> 4.57 at output
POWER = {
    "Underwater hip, DiveMate class": dict(
        vdc=24.0, gear=9.0, w_nl=12.5, km2=KM2_AK80, pp=21, L=58e-6, tau_pk=22.0, cycle=1.59,
        rise=0.60 * 1.59, fall=0.30 * 1.59, w_pk=1.4,
        note="V, gear, no-load speed, 22 N*m: paper. Km^2, pp, L: AK80-9 proxy. cycle, joint speed: EST"),
    "Land knee QDD, AK80-9 (squat)": dict(
        vdc=22.2, gear=9.0, w_nl=100 * 22.2 * 2 * np.pi / 60 / 9, km2=KM2_AK80, pp=21, L=58e-6, tau_pk=15.7,
        cycle=3.0, rise=1.2, fall=0.9, w_pk=1.6,
        note="V, 15.7 N*m: paper. gear, KV, Kt, R, pp, L: datasheet. cycle, pulse edges, joint speed: EST"),
}


def synthetic_mission(c, n_cycles=10):
    """Raised-cosine assist torque once per cycle; joint speed a sinusoid peaking with the torque (positive work)."""
    t = np.arange(0, n_cycles * c["cycle"], DT)
    ph = np.mod(t, c["cycle"])
    t0 = 0.1 * c["cycle"]
    tau = np.zeros_like(t)
    up = (ph >= t0) & (ph < t0 + c["rise"])
    dn = (ph >= t0 + c["rise"]) & (ph < t0 + c["rise"] + c["fall"])
    tau[up] = c["tau_pk"] * (0.5 - 0.5 * np.cos(np.pi * (ph[up] - t0) / c["rise"]))
    tau[dn] = c["tau_pk"] * (0.5 + 0.5 * np.cos(np.pi * (ph[dn] - t0 - c["rise"]) / c["fall"]))
    qd = c["w_pk"] * np.cos(2 * np.pi * (ph - t0 - c["rise"]) / c["cycle"])
    return dict(t=t, tau=tau, qd=qd)


def set_motor(c):
    """Point the E1 module at this class's motor and bus (E1 reads its module constants at call time)."""
    e1.VDC, e1.GEAR = c["vdc"], c["gear"]
    e1.LAMBDA = (c["vdc"] / np.sqrt(3)) / (c["gear"] * c["w_nl"])
    e1.KT = 1.5 * e1.LAMBDA
    e1.R_PH = (c["gear"] * e1.KT) ** 2 / (1.5 * c["km2"])
    e1.POLE_PAIRS, e1.L_PH = c["pp"], c["L"]


def power_numbers(m, env="pool water 27 C, 0.46 m/s"):
    el = e1.electrical(m)
    out = dict(i_peak=float(el["i"].max()), p_mech=float(np.mean(np.maximum(el["p_mech"], 0))),
               p_cu=float(np.mean(el["p_cu"])), mod_peak=float(el["mod"].max()))
    for tag, dev, fsw in (("Si_20k", "Si: Infineon BSC035N10NS5 (100 V OptiMOS 5)", 20e3),
                          ("GaN_40k", "GaN: EPC2218 (100 V eGaN)", 40e3),
                          ("GaN_20k", "GaN: EPC2218 (100 V eGaN)", 20e3)):
        r = e1.simulate(e1.DEVICES[dev], fsw, el, m["t"], e1.ENVIRONMENTS[env])
        out[f"p_inv_{tag}"] = r["p_inv_avg"]
        out[f"p_batt_{tag}"] = out["p_mech"] + out["p_cu"] + r["p_ripple"] + r["p_inv_avg"] + e1.P_IDLE
    out["i_batt_mean_Si_20k"] = out["p_batt_Si_20k"] / e1.VDC
    out["gan_saving_pct"] = 100 * (1 - out["p_batt_GaN_40k"] / out["p_batt_Si_20k"])
    out["gan_saving_same_fsw_pct"] = 100 * (1 - out["p_batt_GaN_20k"] / out["p_batt_Si_20k"])
    out["peak_phase_over_mean_batt"] = out["i_peak"] / out["i_batt_mean_Si_20k"]
    # the synthetic profile reproduces inverter loss but not mechanical power (Sim D check), so the robust
    # figures are the saving in W and its share of the electrical overhead (battery power minus mechanical)
    out["inv_saving_W"] = out["p_inv_Si_20k"] - out["p_inv_GaN_40k"]
    out["saving_share_upper_pct"] = 100 * out["inv_saving_W"] / (out["p_batt_Si_20k"] - out["p_mech"])
    return out


def part_b():
    defaults = {k: getattr(e1, k) for k in ("VDC", "GEAR", "LAMBDA", "KT", "R_PH", "POLE_PAIRS", "L_PH")}
    out = {}
    # check: the synthetic recipe on Sim D's own motor and mission statistics vs the real logged mission
    real = e1.mission()
    out["Underwater knee, cable (this model)"] = dict(real=power_numbers(real))
    t, tau, qd = real["t"], real["tau"], real["qd"]
    cyc = 2.347
    simd = dict(tau_pk=float(np.percentile(tau, 99.5)), w_pk=float(np.percentile(np.abs(qd[tau > 1.0]), 99)),
                cycle=cyc, rise=E6["knee_pulse"]["rise_10_90_s"] / RC_10_90,
                fall=0.4 * E6["knee_pulse"]["rise_10_90_s"] / RC_10_90)
    out["Underwater knee, cable (this model)"].update(synthetic=power_numbers(synthetic_mission(simd)),
                                                       synthetic_params=simd)
    for name, c in POWER.items():
        set_motor(c)
        out[name] = dict(synthetic=power_numbers(synthetic_mission(c)), params={k: v for k, v in c.items()})
    for k, v in defaults.items():
        setattr(e1, k, v)
    return out


ENC_CLASSES = {      # gear, rotor inertia (kg m^2), encoder bits in use, peak assist torque (N*m), source
    "Underwater knee, cable (this model)": (GEAR_RATIO, J_ROTOR, 14, 16.0, "Sim D assumptions; 14-bit EST"),
    "Land knee QDD, AK80-9": (9.0, 1118.3e-7, 16, 15.7, "datasheet (16-bit integrated encoder)"),
    "Land hip QDD, M-BLUE (U8-KV100)": (9.0, 0.12e-3, 14, 25.0, "paper; AS5047P 14-bit in the DAP family"),
}


def part_c():
    e5 = json.load(open(os.path.join(OUT, "e5_robustness.json")))["rows"]
    ref = {r["seed"]: r["torque_chatter_Nm"] for r in e5 if r["case"] == "24-bit"}
    cal = []
    for b in (8, 10, 12):
        q = np.mean([np.sqrt(max(0.0, r["torque_chatter_Nm"] ** 2 - ref[r["seed"]] ** 2))
                     for r in e5 if r["case"] == f"{b}-bit"])
        cal.append(q / quant_chatter(b, GEAR_RATIO, J_ROTOR, POS_BW_HZ)[0])
    k = float(np.mean(cal))                       # law -> closed-loop calibration (E5, 8-12 bits)
    out = dict(calibration=k, calibration_by_bits=dict(zip((8, 10, 12), cal)), classes={})
    for name, (g, jr, bits, tpk, src) in ENC_CLASSES.items():
        row = dict(gear=g, j_rotor=jr, bits=bits, tau_pk=tpk, source=src)
        row["chatter_Nm"] = k * quant_chatter(bits, g, jr, POS_BW_HZ)[0]
        row["chatter_pct_of_peak"] = 100 * row["chatter_Nm"] / tpk
        need = [b for b in range(8, 25) if 100 * k * quant_chatter(b, g, jr, POS_BW_HZ)[0] / tpk <= 1.0]
        row["min_bits_1pct"] = need[0] if need else None
        row["gear_optimum"] = float(np.sqrt(9e-5 / jr))           # G* = sqrt(J_link / J_rotor), same link inertia
        out["classes"][name] = row
    gears = [1, 2, 3, 4, 6, 9, 12, 20, 36, 60, 123]
    out["vs_gear"] = {str(b): dict(gear=gears, chatter_Nm=[k * quant_chatter(b, g, J_ROTOR, POS_BW_HZ)[0]
                                                           for g in gears]) for b in (12, 14, 16)}
    return out


E6 = json.load(open(os.path.join(OUT, "e6_reduced.json")))


def main():
    res = dict(adc=part_a(E6), power=part_b(), encoder=part_c(), rc_10_90_share=RC_10_90)
    json.dump(res, open(os.path.join(OUT, "e7_classes.json"), "w"), indent=1, default=float)
    print("(a) peak under-read (%) and min ODR for <= 2 %")
    for n, r in res["adc"].items():
        ur = "  ".join(f"{k.split(' @')[0][:7]}@{ADCS[k][0]}:{v:5.1f}" for k, v in r["under_read_pct"].items())
        print(f"  {n:38s} rise10-90 {r['rise_10_90_s']:.3f}s LC={r['load_cell']!s:5s} {ur}  "
              f"min ODR sinc3 {r['min_odr_sinc3_2pct']} sinc4 {r['min_odr_sinc4_2pct']}")
    print("(b) power stage")
    for n, r in res["power"].items():
        for kind in ("real", "synthetic"):
            if kind in r:
                p = r[kind]
                print(f"  {n:38s} {kind:9s} i_pk {p['i_peak']:5.1f} A  mod {p['mod_peak']:.2f}  p_mech {p['p_mech']:5.2f}"
                      f"  p_cu {p['p_cu']:5.2f}  inv Si20 {p['p_inv_Si_20k']:.2f} GaN40 {p['p_inv_GaN_40k']:.2f} W"
                      f"  batt Si {p['p_batt_Si_20k']:5.2f} W  GaN saves {p['gan_saving_pct']:4.1f} % "
                      f"(same fsw {p['gan_saving_same_fsw_pct']:4.1f} %)  i_pk/i_batt {p['peak_phase_over_mean_batt']:.0f}"
                      f"  saves {p['inv_saving_W']:.2f} W = <= {p['saving_share_upper_pct']:.1f} % of overhead")
    print(f"(c) encoder law, calibration x{res['encoder']['calibration']:.2f}")
    for n, r in res["encoder"]["classes"].items():
        print(f"  {n:38s} G {r['gear']:g} Jr {r['j_rotor']:.2e}  {r['bits']} bit -> {r['chatter_Nm']:.3f} N*m "
              f"({r['chatter_pct_of_peak']:.2f} % of peak)  min bits for 1 %: {r['min_bits_1pct']}  G* {r['gear_optimum']:.2f}")


if __name__ == "__main__":
    main()
