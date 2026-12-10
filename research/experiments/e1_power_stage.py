"""
E1: silicon MOSFET vs GaN FET three-phase inverter for the exo's BLDC, driven by the real mission profile.

1. A closed-loop assist-on run of Simulation D logs the motor's output torque and speed at 2 kHz
   (last 20 kicks, cached in results/e1_mission.npz).
2. A motor model consistent with Sim D's assumptions turns that into phase current, back-EMF and
   modulation index: no-load output speed 78 rad/s at 48 V (SVPWM) fixes Kt; Sim D's copper-loss constant
   KM2 fixes the phase resistance.
3. Per-device loss model (conduction with Rds(on)(Tj), hard-switching overlap, Coss, reverse recovery,
   dead-time reverse conduction, gate drive) plus motor current-ripple copper loss, swept over switching
   frequency; a 3-node thermal network (junction -> driver board -> capsule -> water/air) gives Tj(t).

    python e1_power_stage.py      (~30 s; first run adds the 20 s MuJoCo log)  ->  results/e1_power.json
"""
import json
import os

import numpy as np

from exp_common import OUT, run

VDC = 48.0
GEAR = 6.0
OMEGA_NL_OUT = 78.0                     # rad/s, Sim D exo_params.OMEGA_NOLOAD [ASSUMED there]
KM2 = 1.6                               # (N*m)^2/W at the output, Sim D exo_params.KM2 [ASSUMED there]
LAMBDA = (VDC / np.sqrt(3)) / (GEAR * OMEGA_NL_OUT)   # V*s/rad: phase back-EMF amplitude per rotor rad/s
KT = 1.5 * LAMBDA                       # N*m per A of phase-current amplitude (Id = 0)
R_PH = (GEAR * KT) ** 2 / (1.5 * KM2)   # ohm per phase, reproduces Sim D's copper loss
L_PH = 100e-6                           # H per phase [ASSUMED, low-inductance 48 V outrunner/frameless class]
POLE_PAIRS = 7                          # [ASSUMED]
P_IDLE = 3.0                            # W electronics, Sim D

# Device parameters (datasheet typ. unless noted; Rds_max at the drive voltage, tc = Rds rise per K,
# Qsw = Qgd + Qgs/2 switching charge, Ig = gate current during the Miller plateau, t_dead per edge,
# Vrev = reverse-conduction drop during dead time, rth_jc = junction-to-case (cooled side)).
# Values from the manufacturer datasheets in research_notes/.../electronics_semiconductors.md (Sec. 1);
# tc from each datasheet's Rds(on)-vs-Tj graph (normalised value at 125 C); t_dead = DRV8353 200 ns setting
# for Si, 15 ns (TI GaN reference designs, 12.5-16.6 ns) for GaN.
DEVICES = {
    "Si: Infineon BSC035N10NS5 (100 V OptiMOS 5)": dict(          # Qsw = datasheet Qsw
        rds=3.5e-3, tc=0.0048, qg=70e-9, vgs=10.0, qsw=23e-9, qoss=91e-9, qrr=122e-9,
        ig=1.0, t_dead=200e-9, vrev=0.82, rth_jc=0.8),
    "Si: TI CSD19531Q5A (100 V NexFET)": dict(
        rds=6.4e-3, tc=0.0070, qg=37e-9, vgs=10.0, qsw=6.6e-9 + 10.5e-9 / 2, qoss=97e-9, qrr=226e-9,
        ig=1.0, t_dead=200e-9, vrev=0.8, rth_jc=1.0),
    "GaN: EPC2218 (100 V eGaN)": dict(
        rds=3.2e-3, tc=0.0067, qg=10.5e-9, vgs=5.0, qsw=1.5e-9 + 3.2e-9 / 2, qoss=46e-9, qrr=0.0,
        ig=1.0, t_dead=15e-9, vrev=2.2, rth_jc=0.5),
    "GaN: EPC2302 (100 V eGaN, PQFN)": dict(                      # Qgs not parsed: EPC2218 ratio assumed
        rds=1.8e-3, tc=0.0067, qg=23e-9, vgs=5.0, qsw=2.3e-9 + 7.0e-9 / 2, qoss=85e-9, qrr=0.0,
        ig=1.0, t_dead=15e-9, vrev=2.2, rth_jc=0.2),
}
FSW = [20e3, 40e3, 80e3, 100e3, 200e3]
# Thermal network: 6 FETs on one board; board -> capsule wall through a thermal pad; capsule -> surroundings.
TJ_TAU = 3e-3                           # s, junction-to-case time constant (package class)
R_BOARD, C_BOARD = 2.0, 30.0            # K/W board -> capsule, J/K board + spreader [ASSUMED]
C_CAPSULE = 900.0                       # J/K, ~1 kg of aluminium + contents [ASSUMED]
A_CAPSULE = 0.053                       # m^2, 120 mm drum, ~80 mm long (from the CAD capsule class)
ENVIRONMENTS = {"pool water 27 C, 0.46 m/s": (27.0, 500.0), "open water 10 C": (10.0, 500.0),
                "bench in still air 35 C": (35.0, 10.0)}   # (ambient C, h W/m^2K) [h ASSUMED class values]


def mission():
    path = os.path.join(OUT, "e1_mission.npz")
    if not os.path.exists(path):
        s, _ = run(log=True)
        log = np.array(s.log)
        t0 = log[-1, 0] - 20 * 2.3                      # keep the last ~20 kicks
        log = log[log[:, 0] >= t0]
        np.savez(path, t=log[:, 0], tau=log[:, 1], qd=log[:, 2], T=log[:, 3], phase=log[:, 4])
    return dict(np.load(path))


def electrical(m):
    w_r = GEAR * m["qd"]                                # rotor speed, rad/s
    i = np.abs(m["tau"]) / (GEAR * KT)                  # phase-current amplitude, A
    e = LAMBDA * w_r                                    # back-EMF amplitude (signed with speed)
    vr = e + R_PH * i * np.sign(m["tau"])               # resistive + EMF part, along the current
    vx = POLE_PAIRS * w_r * L_PH * i                    # inductive part, 90 deg
    v = np.hypot(vr, vx)
    p_mech = m["tau"] * m["qd"]
    p_cu = 1.5 * R_PH * i ** 2
    return dict(i=i, v=v, mod=v / (VDC / np.sqrt(3)), p_mech=p_mech, p_cu=p_cu)


def device_losses(dev, i, tj, fsw):
    """Inverter losses (W, all 3 legs) for phase-current amplitude i and junction temperature tj."""
    rds = dev["rds"] * (1 + dev["tc"] * (tj - 25.0))
    iavg = 2 * i / np.pi                                 # mean |i| over the sine
    t_edge = dev["qsw"] / dev["ig"]
    p_cond = 3 * rds * i ** 2 / 2
    p_sw = 3 * VDC * iavg * t_edge * fsw                 # one on + one off edge per leg per period
    p_oss = 3 * dev["qoss"] * VDC * fsw
    p_rr = 3 * dev["qrr"] * VDC * fsw
    p_dead = 3 * 2 * dev["t_dead"] * fsw * dev["vrev"] * iavg
    p_gate = 3 * 2 * dev["qg"] * dev["vgs"] * fsw
    return dict(cond=p_cond, sw=p_sw, oss=p_oss, rr=p_rr, dead=p_dead, gate=p_gate)


def simulate(dev, fsw, el, t, env):
    """Capsule (tau 30-1700 s) and board (tau ~60 s) sit at their mission-average temperature; the junction
    (tau 3 ms) follows the loss waveform through a one-pole filter. Rds(on)(Tj) is iterated to convergence."""
    t_amb, h = env
    dt = t[1] - t[0]
    ripple = VDC / (4 * L_PH * fsw)                     # A peak-to-peak, worst duty
    p_ripple = 3 * R_PH * (ripple / np.sqrt(12)) ** 2
    a = dt / (TJ_TAU + dt)
    tj = np.full(len(t), t_amb)
    for _ in range(4):
        L = device_losses(dev, el["i"], tj, fsw)
        p_all = sum(L.values())
        p_dev = p_all - L["gate"]                       # heat in the six FETs
        t_cap = t_amb + (el["p_cu"].mean() + p_ripple + p_all.mean() + P_IDLE) / (h * A_CAPSULE)
        t_board = t_cap + p_dev.mean() * R_BOARD
        p_fet = p_dev / 4                               # hottest device: ~1/4 of the bridge loss at any instant
        tj = t_board + dev["rth_jc"] * _lowpass(p_fet, a)
    return dict(p_inv_avg=float(p_all.mean()), p_inv_peak=float(p_all.max()), p_ripple=p_ripple,
                tj_max=float(tj.max()), t_capsule=float(t_cap), ripple_app=ripple,
                loss_split={k: float(np.mean(v)) for k, v in L.items()})


def _lowpass(x, a):
    from scipy.signal import lfilter
    y0 = x[: int(1 / a)].mean()
    return lfilter([a], [1, a - 1], x, zi=[(1 - a) * y0])[0]


def main():
    m = mission()
    el = electrical(m)
    T = m["t"][-1] - m["t"][0]
    base = dict(i_peak=float(el["i"].max()), i_rms_mission=float(np.sqrt(np.mean(el["i"] ** 2 / 2))),
                mod_max=float(el["mod"].max()), p_mech_avg=float(np.mean(np.maximum(el["p_mech"], 0))),
                p_cu_avg=float(np.mean(el["p_cu"])), kt=KT, r_ph=R_PH, duration_s=float(T),
                tau_peak=float(np.abs(m["tau"]).max()), qd_peak=float(np.abs(m["qd"]).max()))
    print("mission:", {k: round(v, 3) for k, v in base.items()})
    rows = []
    for name, dev in DEVICES.items():
        for fsw in FSW:
            for env_name, env in ENVIRONMENTS.items():
                r = simulate(dev, fsw, el, m["t"], env)
                p_batt = base["p_mech_avg"] + base["p_cu_avg"] + r["p_ripple"] + r["p_inv_avg"] + P_IDLE
                r.update(device=name, fsw_kHz=fsw / 1e3, env=env_name, p_batt_avg=p_batt,
                         eff_inverter=1 - r["p_inv_avg"] / (p_batt - P_IDLE),
                         hours_on_battery=124.8 / p_batt)
                rows.append(r)
                if env_name.startswith("pool"):
                    print(f"{name:46s} {fsw/1e3:5.0f} kHz  inverter {r['p_inv_avg']:5.2f} W avg / {r['p_inv_peak']:5.1f} W peak"
                          f"  ripple-Cu {r['p_ripple']:4.2f} W  Tj max {r['tj_max']:5.1f} C  battery {p_batt:5.1f} W")
    json.dump(dict(mission=base, rows=rows), open(os.path.join(OUT, "e1_power.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
