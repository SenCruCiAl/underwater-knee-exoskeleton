# Software semiconductor experiments E1–E4

Four small experiments that test the exoskeleton's semiconductor parts against what the device actually does in the water. Each one runs on the project's MuJoCo hardware simulation (Simulation D). It is the paper's controller with the motor, gearbox, clutch, Bowden cable and fluid forces in the loop. Each experiment swaps in a model of a real chip, built from its datasheet values.

All results are model predictions to check on the bench. Datasheet values and their sources are in `../research_notes/Underwater knee exoskeleton landscape/electronics_semiconductors.md`.

## Summary

| # | Question | Parts compared | Result | What it changes in the hardware plan |
|---|---|---|---|---|
| E1 | How much do the motor-drive transistors lose, and how hot do they get in a sealed capsule? | 2 Si MOSFETs vs 2 GaN FETs, 20–200 kHz switching | Phase current peaks at **30 A** (assist ~13–19 A). GaN cuts inverter loss about **3–5×** at the same frequency (EPC2218 0.37–0.54 W vs Si 1.1–2.6 W at 20–40 kHz). Best GaN point (EPC2218, 40 kHz): **17.7 W** battery power vs **19.0 W** for the best Si point (−7%, +0.5 h). In water the capsule stays within 1 °C of the water. Up to 100 kHz, junctions run at most 4 °C above the water with GaN and 16 °C with Si. On a bench in still air the capsule settles at **56–66 °C**. | The plan's "≥10 A peak" driver is too small: size it for **≥30 A phase current** (≥40 A with margin). Prefer GaN at ~40 kHz. Run bench tests with cooling or time limits, because the bench, not the dive, is the thermal worst case. |
| E2 | Is the load-cell ADC fast and quiet enough for the force iteration (Eq. 4)? | HX711 (10 / 80 SPS), NAU7802 (320), ADS1220 (1–2 k), ADS131M04 (4 k) | **HX711 at 10 SPS breaks force control:** its lagged reading makes Eq. 4 wind the cable to **259 N** (target 160 N; design load 250 N). 80 SPS adds +2%. 320 SPS or faster is identical to an ideal sensor. ADC noise (≤0.05 N) is irrelevant. An uncorrected 3 N cold-water zero drift costs −2.5% force. | Use **≥320 SPS** with short settling (ADS1220 / NAU7802 class). Never run an HX711 with RATE low (10 SPS). Re-zero the load cell in the water before each dive. |
| E3 | Does IMU grade affect the knee-angle trigger? | Xsens MTi-3, ICM-42688-P, LSM6DSV16X, BMI270, MPU-6050; fusion time constant 0.1–2 s | All five chips give the **same** 1.09° RMS knee error at τ = 0.5 s. The error comes from the leg's own acceleration (0.41° at τ = 2 s, 2.83° at 0.1 s). No missed or double triggers, timing within 0.7% of the kick. A realistic **5° soft-tissue / strap error** is what hurts: trigger spread ×10 (0.28% → 2.75% of the kick), assist torque **−10%**. | A ~$5 MEMS IMU can replace the Xsens module. Spend the effort on **rigid IMU mounting** on the cuffs and a fusion time constant of 1–2 s. |
| E4 | How many encoder bits does the motor loop need? | 8–18 bits per rotor turn (AS5600 12-bit, AS5047P / MA730 14-bit) | 14 bits adds no torque chatter; 12 bits adds 0.15 N·m RMS; 10 bits 0.58; 8 bits 1.67 N·m and +13% energy. Force tracking is unaffected down to 8 bits. | Use **≥12 bits, 14 recommended** (AS5047P / MA730 class). Separately, the 200 Hz stepped position command already causes 1.36 N·m of chatter; interpolating it at the drive rate is a free improvement. |

## Method: the harness (`exp_common.py`)

`ProbeSim` subclasses `ExoSim` from `MuJoCo Simulation/exo_sim.py` and leaves the diver, hardware, physics and controller untouched. It changes only what the controller *measures*:

- **Load cell → ADC (E2):** the true cable tension, at the 2 kHz physics rate, goes through a delta-sigma filter: one boxcar per conversion period, cascaded N times (N = settling time in conversions). Noise is input-referred via the LSB210's 22.5 µV/N (445 N, 2 mV/V, 5 V excitation), then quantised. The 200 Hz controller reads the latest finished conversion.
- **IMUs (E3):** for each of the thigh and shank IMUs, a 1-D complementary filter fuses:
  - **gyro:** white noise from the noise density, plus a Gauss–Markov bias from the bias instability;
  - **accelerometer:** white noise, plus the tilt error caused by the segment's acceleration, which is computed from the simulated IMU position. In water, buoyancy makes the accelerometer read +1 g, as on land.

  The knee angle is the thigh estimate minus the shank estimate. An optional slow Gauss–Markov term (0.3 s) models soft-tissue and strap motion.
- **Encoder (E4):** the rotor angle is quantised to 2^bits counts per turn. The drive differentiates it through a 500 Hz filter for the D term of the 41 Hz position loop.
- **Power stage (E1):** logs the motor's output torque and speed for the last ~20 kicks of a closed-loop assist run.

Each run lasts 120 s, about 50 kicks. The force iteration settles in about 12 kicks, and the results average the last 20. Every case uses the same random seed, so the kick sequence (6% period and 4% amplitude variability) is identical across cases and the comparisons are paired. The no-probe harness reproduces Simulation D's validation run exactly (165.56 N peak cable force at 50 s).

## E1 — Si vs GaN motor-drive inverter (`e1_power_stage.py`)

**Motor model.** It is consistent with Sim D's assumptions:
- **Torque constant:** a no-load output speed of 78 rad/s at 48 V (space-vector PWM) fixes Kt = 0.089 N·m/A per amplitude ampere.
- **Phase resistance:** Sim D's copper-loss constant fixes it at R = 0.118 Ω.
- **Assumed:** L = 100 µH and 7 pole pairs.

**Mission (Sim D, assist on, 160 N):**
- **Torque and current:** peak output torque 16 N·m in the return stroke, giving 30.0 A phase-current amplitude. The assist itself draws 13–19 A for about 0.5 s per kick.
- **Averages:** mission RMS phase current 4.6 A; peak modulation index 0.50.
- **Power:** mean mechanical power 6.4 W; mean copper loss 7.4 W.

**Loss model, per leg:**
- conduction: Rds(on)(Tj) · I²/2
- hard switching: Vdc · mean|i| · (Qsw/Ig) · fsw
- output capacitance: Qoss · Vdc · fsw
- reverse recovery: Qrr · Vdc · fsw (zero for GaN)
- dead-time reverse conduction: 2 · t_dead · fsw · Vrev · mean|i|
- gate drive: 2 · Qg · Vgs · fsw

The motor's current-ripple copper loss is 3 · R · (ΔI/√12)², with ΔI = Vdc/(4·L·fsw).

**Thermal network:**
- **Junction:** follows the loss with a 3 ms time constant.
- **Board:** reaches the capsule through 2 K/W.
- **Capsule:** reaches the surroundings through h · A, with A = 0.053 m². h = 500 W/m²K in water, 10 W/m²K in still air (assumed class values).
- Rds(on)(Tj) is iterated to convergence.

**Parameters (datasheet):**

| Device | Rds(on) max | Rise at 125 °C | Qg | Qsw | Qoss | Qrr | Reverse drop | RthJC | Dead time used |
|---|---|---|---|---|---|---|---|---|---|
| Infineon BSC035N10NS5 (Si) | 3.5 mΩ @ 10 V | ×1.48 | 70 nC | 23 nC | 91 nC | 122 nC | 0.82 V | 0.8 K/W | 200 ns |
| TI CSD19531Q5A (Si) | 6.4 mΩ @ 10 V | ×1.70 | 37 nC | 11.9 nC | 97 nC | 226 nC | 0.8 V | 1.0 K/W | 200 ns |
| EPC2218 (GaN) | 3.2 mΩ @ 5 V | ×1.67 | 10.5 nC | 3.1 nC | 46 nC | 0 | 2.2 V | 0.5 K/W | 15 ns |
| EPC2302 (GaN) | 1.8 mΩ @ 5 V | ×1.67 (EPC2218 assumed) | 23 nC | 5.8 nC (Qgs assumed) | 85 nC | 0 | 2.2 V | 0.2 K/W | 15 ns |

**Results (pool water, 27 °C):**

| Device | fsw | Inverter loss, mean / peak (W) | Largest loss terms (W) | Motor ripple loss (W) | Battery power (W) | Hours on 124.8 Wh | Tj max (°C) |
|---|---|---|---|---|---|---|---|
| BSC035N10NS5 | 20 kHz | 1.12 / 7.2 | Qrr 0.35, Coss 0.26, cond 0.22 | 1.07 | 19.0 | 6.6 | 30.5 |
| BSC035N10NS5 | 40 kHz | 2.03 / 9.6 | Qrr 0.70, Coss 0.52, sw 0.31 | 0.27 | 19.1 | 6.5 | 32.4 |
| BSC035N10NS5 | 100 kHz | 4.73 / 16.7 | Qrr 1.76, Coss 1.31, sw 0.78 | 0.04 | 21.6 | 5.8 | 38.5 |
| CSD19531Q5A | 20 kHz | 1.52 / 11.1 | Qrr 0.65, cond 0.42, Coss 0.28 | 1.07 | 19.4 | 6.4 | 32.1 |
| CSD19531Q5A | 100 kHz | 5.95 / 19.7 | Qrr 3.25, Coss 1.40, cond 0.45 | 0.04 | 22.8 | 5.5 | 42.5 |
| **EPC2218** | 20 kHz | 0.37 / 4.8 | cond 0.21, Coss 0.13 | 1.07 | 18.3 | 6.8 | 28.5 |
| **EPC2218** | **40 kHz** | **0.54 / 5.2** | Coss 0.26, cond 0.21 | 0.27 | **17.7** | **7.1** | 28.9 |
| **EPC2218** | 100 kHz | 1.05 / 6.4 | Coss 0.66, cond 0.21 | 0.04 | 17.9 | 7.0 | 30.0 |
| EPC2302 | 40 kHz | 0.73 / 3.8 | Coss 0.49, cond 0.12 | 0.27 | 17.8 | 7.0 | 29.0 |

**Other environments (EPC2218 / BSC035N10NS5 at 40 kHz):**

| Environment | Capsule temperature (°C) | Tj max (°C) |
|---|---|---|
| Open water, 10 °C | 10.4 | 11.8 / 15.4 |
| Bench in still air, 35 °C | 56–59 | 57.9 / 64.2 |

![E1](results/fig_e1_power_stage.png)

**Findings:**
1. **Size the inverter for phase current, not battery current.** Battery current averages well under 1 A, but the phase current reaches 30 A, because at low speed the inverter steps the voltage down and the current up.
2. **The average load is light,** so frequency-dependent losses dominate: reverse recovery and Coss in silicon, Coss in GaN. GaN's zero Qrr and 15 ns dead time cut inverter loss about 3–5× at the same frequency. GaN also lets the switching frequency rise to 40–100 kHz, which removes the ~1 W of motor ripple loss seen at 20 kHz. Net result: about 7% less battery power, or about half an hour more per charge.
3. **Water is an excellent heat sink.** In water no part runs hot. The thermal risk is the bench test in still air, where the capsule approaches ~60 °C at steady state. That is close to typical Li-ion limits, and the battery shares the capsule.
4. **Free improvement:** the stepped 200 Hz position command adds about ±5 A of ripple (Fig. a, light trace). Interpolate the command at the drive rate.

**Limits:**
- The motor parameters are inferred from Sim D's assumptions, not taken from a datasheet.
- The switching model is first-order: charge-based edges and a fixed 1 A gate current.
- The thermal resistances of the board-to-wall path are assumptions.
- The published vendor comparisons (TIDA-00909, TIDA-010936, EPC system test) agree on the direction of these results but not at this load.

## E2 — load-cell ADC vs force control (`e2_loadcell_adc.py`)

| ADC (datasheet) | Rate | Settling (conversions) | Input noise | Noise in N | True peak force, mean ± SD (N) | RMS error vs 160 N | Peak assist torque (N·m/kg) |
|---|---|---|---|---|---|---|---|
| Ideal (Sim D default) | instant | 0 | — | 0.5 | 154.2 ± 29.1 | 29.7 | 0.191 |
| HX711 | 10 SPS | 4 (400 ms) | 50 nV | 0.002 | **259.4 ± 28.1** | **103.3** | **0.321** |
| HX711 | 80 SPS | 4 (50 ms) | 90 nV | 0.004 | 157.7 ± 29.2 | 29.3 | 0.195 |
| NAU7802 | 320 SPS | 4 (assumed) | 300 nV (scaled) | 0.013 | 154.6 ± 29.2 | 29.7 | 0.191 |
| ADS1220 | 1000 SPS | 1 | 0.70 µV | 0.031 | 154.0 ± 29.2 | 29.8 | 0.191 |
| ADS1220 turbo | 2000 SPS | 1 | 0.82 µV | 0.036 | 154.0 ± 29.2 | 29.8 | 0.191 |
| ADS131M04 | 4000 SPS | 3 | 1.2 µV | 0.053 | 154.0 ± 29.2 | 29.8 | 0.191 |
| ADS1220, 1 kSPS + 3.0 N cold zero drift | 1000 SPS | 1 | 0.70 µV | 0.031 | 150.4 ± 29.4 | 30.9 | 0.186 |

![E2](results/fig_e2_loadcell_adc.png)

**Findings:**
1. **The failure mode is lag, not noise.** At 10 SPS each reading averages about 400 ms of force, so the reading at the 30% key point under-reports the peak. Eq. 4 then keeps adding cable until the true peak reaches 259 N, 62% over target and above the 250 N design load. Nothing in the firmware notices, because the *measured* force looks right.
2. **80 SPS is just acceptable** (+2%). The plan's ≥200 SPS rule is right, but the HX711 cannot meet it.
3. **Noise is irrelevant.** Every ADC is at least 10× quieter than the load cell's own 0.9 N nonlinearity and hysteresis.
4. **Cold-water zero drift is the larger real-world error.** The LSB210 is compensated only from 15 to 72 °C; at 0.04% RO/°C a drop to 10 °C gives about 3 N. Re-zero in the water.
5. **Kick-to-kick force variation (SD ≈ 29 N) belongs to the controller,** not the sensor: the per-kick iteration chases kick-to-kick changes in period and amplitude.

**Limits:**
- The sinc^N boxcar is an approximation of each chip's digital filter.
- NAU7802 noise and settling at 320 SPS are not published (assumed).
- The load cell's own nonlinearity, hysteresis and creep are not modelled.

## E3 — MEMS IMU and the knee-angle trigger (`e3_imu_trigger.py`)

| Case | Knee-angle RMS error | Trigger point (% of previous kick) | Missed / double | Peak assist torque (N·m/kg) | Peak cable force (N) |
|---|---|---|---|---|---|
| Sim D default (true + 0.3° white) | 0.3° | 89.4 ± 0.32 | 0 / 0 | 0.191 | 154 |
| Xsens MTi-3, τ 0.5 s | 1.09° | 89.7 ± 0.28 | 0 / 0 | 0.190 | 154 |
| ICM-42688-P, τ 0.5 s | 1.09° | 89.7 ± 0.28 | 0 / 0 | 0.190 | 154 |
| LSM6DSV16X, τ 0.5 s | 1.09° | 89.7 ± 0.28 | 0 / 0 | 0.190 | 154 |
| BMI270, τ 0.5 s | 1.09° | 89.8 ± 0.28 | 0 / 0 | 0.190 | 154 |
| MPU-6050, τ 0.5 s | 1.09° | 89.8 ± 0.28 | 0 / 0 | 0.190 | 154 |
| ICM-42688-P, τ 0.1 / 0.25 / 1 / 2 s | 2.83° / 1.77° / 0.64° / 0.41° | 90.0 / 89.9 / 89.5 / 89.3 | 0 / 0 | 0.190 | 153–154 |
| ICM-42688-P, τ 0.5 s, +0.085 °/s cold bias | 1.09° | 89.7 ± 0.28 | 0 / 0 | 0.190 | 154 |
| **ICM-42688-P, τ 0.5 s, + 5° soft-tissue / strap error** | **5.03°** | **90.3 ± 2.75** | 0 / 0 | **0.172** | **139** |

Noise figures used:

| IMU | Gyro noise (°/s/√Hz) | Accel noise (µg/√Hz) | Bias instability (°/h) |
|---|---|---|---|
| MTi-3 | 0.003 | 70 | 6 |
| ICM-42688-P | 0.0028 | 70 | 10 (assumed) |
| LSM6DSV16X | 0.0028 | 60 | 10 (assumed) |
| BMI270 | 0.007 | 160 | 10 (assumed) |
| MPU-6050 | 0.005 | 400 | 20 (assumed) |

![E3](results/fig_e3_imu_trigger.png)

**Findings:**
1. **Chip grade does not matter for this trigger.** The trigger fires on a slow event (knee 45–75°, rising less than 1° per 10 ms) near maximum flexion. Gyro noise at 200 Hz is about 0.03 °/s, thousands of times smaller than the slope it must resolve.
2. **What a better fusion filter buys** is rejecting the leg's own acceleration, which is identical for every chip. A longer time constant (1–2 s) is safe here because bias drift is small: an extra 0.085 °/s cold-water bias changes nothing.
3. **Mounting is the real risk.** A 5° soft-tissue or strap error, the size reported for two-IMU knee angles against motion capture, spreads the trigger ten-fold and cuts the delivered torque by about 10%: the force iteration samples the wrong moment and the start of assistance jitters.

**Limits:**
- 1-D (sagittal) complementary filter, not the Xsens Kalman filter.
- The diver's torso is fixed in Sim D, so the real segment accelerations will be larger.
- The soft-tissue model is a generic slow random error.

## E4 — encoder resolution (`e4_encoder.py`)

| Encoder | Output resolution | Added torque chatter (RMS N·m, >100 Hz) | Energy (Wh/min, one side) | Peak cable force (N) |
|---|---|---|---|---|
| Continuous (reference, same 500 Hz velocity filter) | — | 0 (baseline 1.36 from the 200 Hz command steps) | 0.2495 | 143.1 |
| 18-bit | 0.0002° | 0.01 | 0.2495 | 143.1 |
| 14-bit (AS5047P, MA730) | 0.0037° | 0.03 | 0.2495 | 143.1 |
| 12-bit (AS5600) | 0.015° | 0.15 | 0.2498 | 143.1 |
| 10-bit | 0.059° | 0.58 | 0.2533 | 143.1 |
| 8-bit | 0.23° | 1.67 | 0.2826 (+13%) | 143.1 |

![E4](results/fig_e4_encoder.png)

**Finding.** Because of the 6:1 gearbox and the slow force loop, the force iteration does not care about the encoder. Quantisation shows up only as velocity-noise torque chatter in the motor loop, which wastes energy and makes noise. 14 bits is free and 12 bits is fine. The E4 reference force (143 N) is lower than in E2/E3 because the original E4 runs lasted 60 s, not 120 s (E5 diagnostic: 144.2 N at 60 s with or without quantisation, 155.9 N at 120 s); the encoder is not the cause.

## Corrections after E5–E7 and the datasheet audit (Dec 2026)

These supersede the matching statements above. The paper (`../paper/manuscript.docx`) uses the corrected values.

- **E1, Si vs GaN ratio.** The silicon Qrr values are datasheet figures at 50 A and 16 A with fast edges. Across the plausible Qrr range the 40 kHz inverter-loss ratio is **2.4–4.8×** (3.7× as modelled), and the GaN battery saving is **0.8–1.1 W**. Over six water-load cases and three seeds the battery power is 19.67–19.80 W (Si, 20 kHz) vs 18.29–18.41 W (GaN, 40 kHz), a 7.0% saving.
- **E2, HX711 at 10 SPS.** The HX711 filter order is not published. With orders 1/2/4 the seed-1 force is 171/189/259 N against 154 N ideal, so 259 N (268.3 ± 7.1 N over five seeds) is an **upper bound**; the overshoot is at least +11% for any order.
- **E3, soft tissue.** The −10% assist torque was one seed. Over five seeds the torque is 0.192 ± 0.023 N·m/kg vs 0.193 rigid: **no robust torque loss**. The trigger spread does grow (5.1 ± 5.7% of the kick, seeds 2.6–13.3%).
- **E4, reference force.** Explained by run length (see the finding above).
- **E8, audit reruns archived** (`e8_audit_reruns.py`, `results/e8_audit.json`, seed 1). HX711 10 SPS filter order 1/2/4: 171.1 / 189.1 / 259.4 N against 154.2 N ideal. Encoder, against a 24-bit reference: AS5047P 0.068° RMS noise adds 0.64 N·m chatter (quadrature) and +4.5 % energy; 0.5 ms read delay adds 0.58 N·m and +4.1 %; AS5600 2 ms delay +9.3 % energy. These replace the earlier scratch values (0.29 N·m, +4.6 %, +9.8 %).
- **E5–E7** (seeds, water-load band, reduced-order laws, other exosuit classes) are in `results/e5_robustness.json`, `e6_reduced.json`, `e7_classes.json` and the paper figures in `../paper/figures/`.

## How to reproduce

Double-click `run_experiments.bat` (about 12 minutes), or run `python e1_power_stage.py`, `e2_loadcell_adc.py`, `e3_imu_trigger.py`, `e4_encoder.py`, `e5_robustness.py`, `e6_reduced_models.py`, `e7_other_exosuits.py` and `make_figures.py` in the `mujoco` conda env. Raw results are in `results/*.json`; the E1 mission profile is in `results/e1_mission.npz`.

## E9: review revisions (water-load retune, 10 seeds, Eq. 3 out of sample)

`e9_revisions.py` → `results/e9_revisions.json`, `results/e9_log.txt` (~17 min on 12 workers).

- **Retune.** Net knee-servo power = knee hydrodynamic dissipation. With added mass ×0.65, power vs drag scale is 8.9 W (×0.1) to 34.5 W (×1.0) per knee. The power balance (0.88 kJ/m, efficiency 0.10 → 38 W for the whole diver) allows at most 19 W per knee → **drag ×0.442 = nominal**; an assumed half share (9.5 W) → drag ×0.121 = low.
- **10 seeds at both loads.** Ideal 155.9 ± 2.0 N; HX711 10 SPS 266.1 ± 6.1 N (+110.2 ± 5.6 N paired); HX711 80 SPS +3.0 N; NAU7802 320 SPS +0.28 N; ADS1220 1 kSPS −0.22 N. Peak phase current 30.02 A; battery 18.2 W (GaN 40 kHz) vs 19.6 W (Si 20 kHz), 7.1 % saving. Peak-demand offload −23.6 % (nominal) / −20.0 % (low). The electronics conclusions do not depend on the water load.
- **Eq. (3).** k = 1.342 fitted on seeds 1–5 at 8/10/12 bits. On new seeds 6–10: 8 bits +24 %, 9 bits +4.6 % (held-out resolution), 10 bits −9.3 %, 11 bits −4.5 % (held out), 12 bits −7.5 %, 14 bits +45 % (extrapolation). Mean |error| over 8–12 bits is 10 %.

## E10: editor checks (A2, A4a–e)

`e10_editor_tasks.py` → `results/e10_editor_tasks.json`, `results/e10_log.txt`; figures by `fig_e10.py` (~20 min on 4 workers).

- **A2, default water load.** Net knee-servo power 33.64 ± 3.72 W (drag ×1, added mass ×1) and 34.47 ± 3.80 W (added mass ×0.65), 3 seeds, 10–70 s. The paper's "about 36 W" came from a single-seed probe; 34 W is the better figure.
- **A4a, power flow.** Battery = mechanical 6.42 + copper 7.43 + ripple 1.07 + inverter 1.12 + electronics 3.00 = 19.04 W (Si, 20 kHz). There is no unexplained gap; the 3 W is the assumed control electronics. Not modeled: 3.08 W of mean braking power is discarded (no regeneration), and gearbox and clutch losses.
- **A4b, GaN dead time 100 ns.** Inverter 0.544 → 0.650 W at 40 kHz; saving vs Si at 20 kHz 7.25 → 6.69 % (20 kHz: 3.94 → 3.66 %).
- **A4c, continuous PI force loop** (Kp 0.5, Ki 10 /s, 3 seeds). Ideal 153.4 ± 0.2 N; HX711 10 SPS 217.4 ± 1.2 N (+64.0 ± 1.1 N); HX711 80 SPS +9.2 ± 0.2 N; NAU7802 320 SPS +1.9 ± 0.5 N; ≥1 kSPS +0.0 N. Latency still ranks the converters; the error size depends on the control law.
- **A4d, fast-event gyro trigger** (50 % of peak extension rate, 20 Hz filter, 42 kicks). The five IMUs: 0.028–0.069 ms RMS timing error. Error 0.93 ms at 0.1 °/s/√Hz (spurious crossings start), above 5 ms between 0.3 and 1 °/s/√Hz. One double crossing in 42 kicks is in the noise-free signal itself.
- **A4e, joint factorial** (Qrr 0/122/244 nC × h 100/500/1000 W/m²K × drag ×0.121/0.442/1.0). Equal-frequency GaN saving 2.11–5.68 %, 40 kHz vs Si 20 kHz 5.41–8.92 %, inverter ratio 2.42–5.02×; Qrr dominates every metric, drag ≤0.3 W of battery power, h only moves Tj (2.2 K). GaN wins in all 27 cases.
