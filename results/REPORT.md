# Knee-extension module: simulation report

Source: Wu et al., IEEE T-RO 41 (2025), doi:10.1109/TRO.2025.3621405. The model is calibrated on one
paper number (peak quadriceps −20.9 %). Every other comparison below is an independent prediction.

## 1. Validation against the paper
| Metric | Model | Paper (mean ± SEM) |
|---|---|---|
| Exo peak torque (N·m/kg) | 0.200 @ 16 % | ≈0.205 @ ≈18 % (Fig. 10b) |
| Exo torque RMSE vs Fig. 10b | 0.029 N·m/kg | – |
| Quad peak, assist-on vs no-exo | -20.9 % (fitted) | −20.9 ± 7.5 %* |
| Quad average, assist-on vs no-exo | -16.2 % | −7.5 ± 13.1 % (n.s.) |
| Quad peak timing, assist-on | 19 % | ≈23 % |
| Quad curve RMSE vs Fig. 10c | 0.037 | – |
| Quad peak, assist-off vs no-exo | 0.9 % | +37.9 ± 23.2 % (n.s.) |

* Effective transfer ratio η = **0.89** (fraction of exo torque that offloads the quadriceps).
* Implied quadriceps peak ≈ **39 % MVC**. Hydrodynamic peak knee-extension demand ≈ 123 N·m.
* The assist-off increase in the paper is mostly behavioural (the divers changed their kinematics). The model captures only the mechanical part
  (added mass, drag and spring pretension), so it under-predicts that increase by design.

## 2. Design loads for SolidWorks (steady state, 160 N target)
| Quantity | Value |
|---|---|
| Peak cable force | 221 N (99th pct 203 N) |
| Peak knee assist torque | 21.9 N·m |
| Peak motor output torque (incl. Bowden loss) | 12.02 N·m (rated 8, peak 16) |
| Peak pulley speed | 21.8 rad/s |
| Cable excursion per kick | 116 mm |
| Peak mechanical power | 26 W |
| Kicks until F_pk is within 5 % (Eq. 4) | 7 |

## 3. Thresholds for the future controller
**A. Knee-angle trigger (no EMG needed).** θ_min = 45°, θ_max = 75°, slope 0 < Δθ < 1° over 2 samples at 200 Hz, T_min = 1 s.
At 0.3° IMU noise the trigger fires at **88.5 %** of the previous kick (paper: ≈90 %), with timing SD 0.35 % of the cycle, 0.0 % missed kicks and 0.0 % double triggers (see fig5).

**B. Quadriceps-EMG onset threshold.** a_th = **0.40 × no-exo peak** (≈ 0.23 in the paper's units).
This sets the assist window from **-2 % to 40 %** of the kick cycle (knee ≈ 61° → 15°).
At that threshold: strike-phase quad reduction 17.9 %, peak -19.8 %, and 0.4 % of the torque impulse lands in the recovery phase or at knee <15°.

**C. Torque magnitude.** No saturation up to 320 N (0.40 N·m/kg): the reduction scales ~linearly with torque (≈ 10.7 % peak quad per 0.1 N·m/kg). This is a model property, so find the real ceiling experimentally.
Over-assist (exo torque above the quadriceps demand) stays below 2 % of the strike phase across the whole sweep.
The motor limits delivered cable force to about 147 N at rated torque and 294 N at peak torque.
The paper's 160 N (0.2 N·m/kg) is inside the effective range.

## 4. Assumptions to replace with measurements
Cable/cuff series stiffness 10 kN/m; spring pretension 10 N; Bowden efficiency 0.8;
lumped quadriceps (OpenSim gait2392, Fmax 5699 N); fin 0.50 × 0.19 m, Cd 1.1; knee-only hydrodynamics (thigh held fixed);
kick-to-kick CV of 6 % (period) and 4 % (amplitude); 60 ms EMG + actuator latency.
The paper's own curves were digitized from Fig. 10 (±~0.02 activation, ±~2° error).
