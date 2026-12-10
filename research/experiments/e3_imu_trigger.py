"""
E3: MEMS IMU grade and fusion time constant vs the paper's knee-angle trigger (closed loop, MuJoCo).

Each case replaces Sim D's knee-angle sensor (true angle + 0.3 deg white noise) with two real MEMS IMUs
(thigh, shank), each fused by a complementary filter. The filter sees the gyro's noise and bias, the
accelerometer's noise, and the leg's own acceleration from the simulation (which tilts the accelerometer's
idea of 'down'). Outputs: knee-angle error, trigger timing, missed/double triggers, delivered torque.

    python e3_imu_trigger.py      (~6 min)  ->  results/e3_imu.json
"""
import json
import os

from exp_common import OUT, ImuPair, run

# Datasheet noise figures: gyro noise density (deg/s/sqrt(Hz)), accel noise density (ug/sqrt(Hz)),
# in-run bias instability (deg/h), from research_notes/.../electronics_semiconductors.md Sec. 3.
# Bias instability is unpublished for the consumer parts: 10-20 deg/h assumed (worse than Xsens' 6).
# MPU-6050 values are from its datasheet (not in the notes).
IMUS = {
    "Xsens MTi-3 (paper-class module)": dict(gyro_nd=0.003, accel_nd_ug=70, bias_inst_dph=6),
    "TDK ICM-42688-P": dict(gyro_nd=0.0028, accel_nd_ug=70, bias_inst_dph=10),
    "ST LSM6DSV16X": dict(gyro_nd=0.0028, accel_nd_ug=60, bias_inst_dph=10),
    "Bosch BMI270": dict(gyro_nd=0.007, accel_nd_ug=160, bias_inst_dph=10),
    "TDK MPU-6050 (legacy hobby part)": dict(gyro_nd=0.005, accel_nd_ug=400, bias_inst_dph=20),
}
SOFT_TISSUE_DEG = 3.5    # per segment, slow (0.3 s) -> ~5 deg knee RMS, as two-IMU vs mocap studies report
TAUS = [0.1, 0.25, 0.5, 1.0, 2.0]
COLD_BIAS_DPS = 0.005 * 17      # ICM-42688-P zero-rate tempco (deg/s/C) x 27 -> 10 C water, no recalibration


def summarise(name, o, **extra):
    o.update(case=name, **extra)
    print(f"{name:52s} err {o.get('knee_err_rms', float('nan')):5.2f} deg rms  trig {o['trig_phase_median']:5.1f}"
          f" +/- {o['trig_phase_sd']:.2f}%  missed {o['missed']}  doubles {o['doubles']}"
          f"  exo {o['exo_peak']:.3f} N*m/kg @ {o['exo_peak_phase']:.0f}%  cable {o['cable_peak']:.0f} N")
    return o


def main():
    rows = [summarise("Sim D default (true angle + 0.3 deg white noise)", run()[1], imu=None, tau=None)]
    for name, p in IMUS.items():                                   # every part at the same filter (tau 0.5 s)
        rows.append(summarise(f"{name}, tau 0.5 s", run(imu=ImuPair(**p, tau=0.5))[1], imu=name, tau=0.5))
    for name in ("TDK ICM-42688-P", "TDK MPU-6050 (legacy hobby part)"):   # fusion time-constant sweep
        for tau in TAUS:
            if tau != 0.5:
                rows.append(summarise(f"{name}, tau {tau} s", run(imu=ImuPair(**IMUS[name], tau=tau))[1],
                                      imu=name, tau=tau))
    p = IMUS["TDK ICM-42688-P"]
    for tau in (0.5, 2.0):                                         # cold water, bias not recalibrated
        rows.append(summarise(f"TDK ICM-42688-P, tau {tau} s, +{COLD_BIAS_DPS:.3f} deg/s cold bias",
                              run(imu=ImuPair(**p, tau=tau, bias_const_dps=COLD_BIAS_DPS))[1],
                              imu="TDK ICM-42688-P", tau=tau, cold=True))
    rows.append(summarise(f"TDK ICM-42688-P, tau 0.5 s, + {SOFT_TISSUE_DEG} deg/segment soft-tissue/mounting error",
                          run(imu=ImuPair(**p, tau=0.5, slow_err_deg=SOFT_TISSUE_DEG))[1],
                          imu="TDK ICM-42688-P", tau=0.5, soft_tissue=True))
    json.dump(rows, open(os.path.join(OUT, "e3_imu.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
