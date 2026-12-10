# Underwater Knee Exoskeleton: Research Summary

Knee-extension module for scuba divers using the flutter kick. This file collects the source paper's data, the four simulations built from it, their results, and the threshold values proposed for a controller.

- **Source paper:** Wu X., Xu M., Zhou Z., Lou W., Zhang T., Zhou Y., Mai J., Wang Q. *An Underwater Exoskeleton for Scuba Diving: Reducing Air Consumption and Muscle Activation Through Knee Assistance.* IEEE Transactions on Robotics, vol. 41, pp. 6364–6381, 2025. doi:10.1109/TRO.2025.3621405 (CC BY 4.0)
- **Project folder:** `Documents\Knee Exoskeleton Simulation\`, with a copy on the Desktop.
- **Status:** simulation and pre-CAD study. Every model number is a prediction to test in the pool, not a measurement.

---

## Contents
1. [Paper: device and controller](#1-paper-device-and-controller)
2. [Paper: experiment and results](#2-paper-experiment-and-results)
3. [Simulation A: Python digital twin](#3-simulation-a-python-digital-twin-knee_exo_simpy)
4. [Simulation B: interactive Knee Assist Lab](#4-simulation-b-interactive-knee-assist-lab-knee_labhtml)
5. [Simulation C: OpenSim + Moco musculoskeletal model](#5-simulation-c-opensim--moco-musculoskeletal-model-opensim_knee)
6. [Paper vs both models](#6-paper-vs-both-models)
7. [Threshold values for the controller](#7-threshold-values-for-the-controller)
8. [Design loads for SolidWorks](#8-design-loads-for-solidworks)
9. [Assumptions and limitations](#9-assumptions-and-limitations)
10. [Suggested next experiments](#10-suggested-next-experiments)
11. [Files and how to run them](#11-files-and-how-to-run-them)
12. [Simulation D: MuJoCo 3D hardware simulation](#12-simulation-d-mujoco-3d-hardware-simulation-mujoco-simulation)

---

## 1. Paper: device and controller

### 1.1 Concept
The suit applies a **knee-extension torque during the strike phase** (downward leg sweep) of the flutter kick. This takes load off the quadriceps, the main thrust-producing muscle group.

**Kick cycle definition:**
- 0% is maximum knee flexion (MKF).
- The **strike phase is 0–50%**; it produces most of the thrust.
- The **recovery phase is 50–100%**, when the leg moves upward.
- One cycle runs from one right-leg MKF to the next.

### 1.2 Hardware
| Part | Specification |
|---|---|
| Layout | Bilateral; back-mounted actuators, leg-worn parts, Bowden cables, Dynamic Waist Strap |
| Motor | Brushless DC with 6:1 planetary reducer. Rated 312 W, rated 8 N·m, peak 16 N·m |
| Battery | Li-ion, 48 V, 2600 mAh |
| Clutch | Clutch-spring mechanism (driving disc, cable pulley, pretensioned spiral torsion spring) acting as a one-way clutch. Engaged: actively pulls the cable. Disengaged: "transparent" mode, only spring pretension |
| Cable pulley radius | 43.5 mm, single wrap |
| Leg-worn parts | 3D-printed TPU thigh and shank cuffs (3 buckles each). A continuum structure of rotation-limited modules keeps the cable off the kneecap. Hinge limits ψᵢ = 0°, 4° or 7.5°. Plate springs 16 or 28 mm × 14 mm × 2 mm. Copper hinge shafts Ø5 mm on 304-steel brackets |
| Linear guide | THK SSEBW9-200 slider (decouples sliding at the knee) |
| Sensors | Waterproof in-line load cell (Futek LSB 210); thigh and shank IMUs (Xsens), sealed with 3M DP100 Plus |
| Sealing | CNC aluminium capsule, rotary seal + O-ring. Rated for 0.5 MPa (50 m depth) |
| Mass | About 9 kg added (lighter than a 12 L cylinder at ~14 kg). More than 2/3 sits at the waist and back, offset by BCD buoyancy |
| Electronics | STM32H743 microcontroller, 200 Hz control loop; Wi-Fi module with SD-card logging |
| Robotic moment arm | **99.01 ± 2.99 mm** (benchtop, 10–70° knee, 10–80 N), roughly constant with angle |
| Position-loop bandwidth | **41.0 Hz**, phase margin 99.1° (no load) |

### 1.3 Control strategy (Sec. II-E)

**1. Phase estimation.** The knee angle is computed as the thigh IMU roll minus the shank IMU roll. A new control cycle is triggered at a **pre-detection (PD) point**, about 90% of the previous kick, when all three conditions hold:
- θ_min < θ_k < θ_max, with θ_min = **45°** and θ_max = **75°**
- 0 < θ_k − θ_{k−2} < θ_slope, with θ_slope = **1°**
- time since the last trigger is greater than T_min = **1 s**

**2. Cycle-time estimate (Eq. 1):**

```
T*_{i+1} = 2/3 · T*_i + 1/3 · T_i
```

**3. Phase variable (Eq. 2):**

```
p = Δt / T*_{i+1} × 100 %
```

**4. Motor-position profile (Eq. 3).** Linear segments between three key points:
- start p_st = **10%**, peak p_pk = **30%**, end p_ed = **55%** of the control cycle
- these correspond to 0%, 20% and 45% of the kick
- after the end point, the motor returns to its baseline P₀ within 5% of the cycle

**5. Force iteration (Eq. 4).** After each assist, every key-point motor position is updated:

```
P^{i+1} = P^i − (F_target − F_measured) / K
```

- K = **30 N/deg**
- F_pk = **160 N** (0.2 N·m/kg × 80 kg)
- F_st = F_ed = **16 N** (10% of F_pk)

---

## 2. Paper: experiment and results

### 2.1 Participants and protocol
- **Divers:** 6 experienced divers (4 male, 2 female). Mass 77.7 ± 10.6 kg, height 1.79 ± 0.08 m, age 32.7 ± 6.3 years, diving experience 6.0 ± 5.4 years.
- **Conditions:** three, in random order. **No exo**; **assist off** (exo worn, clutch disengaged); **assist on**.
- **Trials:** 100 m of flutter kick per trial in a 2 m deep, 50 m long pool at about 27 °C, wearing 3 mm wetsuits.
- **Air cylinder:** 1 L, filled to 90% of 200 atm before each trial.
- **Measurements:**
  - Air use from the cylinder pressure, converted to 25 °C and 1 atm. Net cost of transport = (gross − resting) / distance / body mass.
  - EMG at 2 kHz (Cometa Wave Plus) on 9 right-leg muscles.
  - Kinematics from 7 IMUs at 100 Hz.
  - Exo data at 100 Hz.
- **EMG processing:**
  - High-pass filter 20 Hz, rectify, then low-pass filter 6 Hz (2nd-order Butterworth, zero lag).
  - Normalize to the peak in the no-exo condition.
  - Muscle groups: quadriceps = RF + VL + VM; gastrocnemius = GL + GM.
  - 20 consecutive kicks analysed per trial.
- **Statistics:** one-way repeated-measures ANOVA with LSD post hoc tests, α = 0.05. EMG n = 5, other measures n = 6.

### 2.2 Headline results (mean ± SEM)
| Outcome | Assist on vs no exo | Assist on vs assist off | Assist off vs no exo |
|---|---|---|---|
| **Net air cost** | **−22.7 ± 10.0%** (p = 0.046) | −22.8 ± 5.3% (p = 0.026) | +0.6 ± 11.3% (n.s.) |
| **Peak quadriceps activation** | **−20.9 ± 7.5%** (p = 0.050) | −38.5 ± 7.7% | +37.9 ± 23.2% (n.s.) |
| **Average gastrocnemius activation** | **−20.6 ± 5.3%** | −14.0 ± 8.5% (n.s.) | −5.3 ± 7.2% (n.s.) |

Other results:
- Average cycle time over all 18 trials was **2.183 s**.
- Average diving speed was **0.457 m/s**, with less than 0.014 m/s difference between conditions.

### 2.3 Table II: muscle activation changes (%, mean ± SEM; * = p < 0.05)
| Muscle | | Assist off vs no exo | Assist on vs no exo | Assist on vs assist off |
|---|---|---|---|---|
| Quadriceps | peak | +37.9 ± 23.2 | **−20.9 ± 7.5\*** | **−38.5 ± 7.7\*** |
| | avg | +46.6 ± 24.4 | −7.5 ± 13.1 | **−33.7 ± 7.6\*** |
| Rectus femoris | peak | +22.8 ± 22.0 | **−28.8 ± 7.6\*** | **−38.6 ± 7.0\*** |
| | avg | +34.8 ± 25.1 | −14.6 ± 13.6 | −33.9 ± 5.9 |
| Vastus lateralis | peak | +47.5 ± 27.6 | −21.8 ± 13.4 | **−40.8 ± 12.2\*** |
| | avg | +47.8 ± 27.3 | −7.0 ± 15.1 | −31.9 ± 11.7 |
| Vastus medialis | peak | +63.2 ± 32.4 | −5.8 ± 10.6 | **−36.8 ± 8.3\*** |
| | avg | +58.9 ± 28.1 | −2.0 ± 12.7 | **−34.4 ± 7.5\*** |
| Hamstrings | peak | +22.1 ± 30.5 | +7.1 ± 30.7 | −10.2 ± 11.8 |
| | avg | +17.6 ± 19.9 | +0.9 ± 18.0 | −11.0 ± 11.1 |
| Biceps femoris | peak | +29.0 ± 39.0 | +8.8 ± 28.1 | −2.9 ± 20.9 |
| | avg | +29.4 ± 32.5 | +3.9 ± 21.0 | −11.0 ± 15.4 |
| Semitendinosus | peak | +19.2 ± 24.1 | +6.6 ± 31.4 | −13.4 ± 9.7 |
| | avg | +12.9 ± 14.8 | +0.1 ± 16.5 | −10.2 ± 9.4 |
| Gastrocnemius | peak | −7.8 ± 10.9 | −20.9 ± 6.8 | −9.1 ± 12.2 |
| | avg | −5.3 ± 7.2 | **−20.6 ± 5.3\*** | −14.0 ± 8.5 |
| Gastroc. lateralis | peak | −11.9 ± 8.0 | −20.2 ± 7.3 | −6.5 ± 11.5 |
| | avg | −5.9 ± 6.4 | **−20.2 ± 5.8\*** | −13.5 ± 8.6 |
| Gastroc. medialis | peak | −6.2 ± 12.9 | −22.2 ± 7.7 | −11.6 ± 11.4 |
| | avg | −5.3 ± 8.7 | −21.5 ± 6.4 | −14.6 ± 8.7 |
| Soleus | peak | +0.5 ± 17.3 | −26.0 ± 3.7 | −18.6 ± 13.3 |
| | avg | +7.2 ± 8.2 | **−15.6 ± 4.9\*** | **−19.8 ± 6.6\*** |
| Lower-limb group | avg | n.s. increase | slight decrease (n.s.) | **−23.6 ± 7.1\*** |

### 2.4 Table III: kinematics (%, mean ± SEM; none significant)
| Item | Assist off vs no exo | Assist on vs no exo | Assist on vs assist off |
|---|---|---|---|
| Cycle time | −1.8 ± 3.8 | +9.1 ± 5.6 | +11.2 ± 4.5 |
| Diving speed | +3.3 ± 4.9 | +0.8 ± 3.7 | −2.0 ± 1.8 |
| Hip ROM | −21.1 ± 22.8 | −47.3 ± 5.3 | −11.5 ± 28.3 |
| Knee ROM | −14.0 ± 4.9 | −23.7 ± 6.8 | −10.1 ± 9.9 |
| Ankle ROM | +8.7 ± 11.6 | +7.9 ± 8.7 | +0.5 ± 4.5 |
| Body rotation ROM | +55.6 ± 62.2 | −32.9 ± 16.1 | −43.6 ± 16.4 |

### 2.5 Curves digitized from Fig. 10 (used by every model)
| Signal | No exo | Assist on | Assist off |
|---|---|---|---|
| Knee angle at MKF / minimum | ≈68° / ≈−1° at 53% | ≈63° / ≈10° at 52% | ≈70° / ≈10° |
| Quadriceps peak (normalized) | ≈0.57 at ≈18% | ≈0.45 at ≈23% | ≈0.77 at ≈15% |
| Quadriceps average | ≈0.23 | ≈0.20 | ≈0.32 |
| Gastrocnemius average | ≈0.21 | ≈0.165 | ≈0.20 |
| Exo torque | n/a | peak ≈0.205 N·m/kg at ≈18%; ≈0.04 at 0% | ≈0.01–0.02 N·m/kg (spring) |

Digitizing error is roughly ±2° and ±0.02 activation. The full curves are in `model_data.json`.

### 2.6 What the authors concluded
- About one-fifth of the cost of transport was supplied by the exoskeleton.
- The unpowered device did not raise air cost (inertia and drag were not critical).
- Divers adapted to the device: they used a smaller hip and knee range of motion and a later hip motion, so knee extension overlapped more with hip flexion.
- The drop in quadriceps activity started *before* the assist force, and most muscles activated later. The authors suggest the assistance **could be advanced further**.
- Stated limitations: flutter kick only, a single assist profile, a single speed, pool only, and air consumption is only an indirect energy measure.

---

## 3. Simulation A: Python digital twin (`knee_exo_sim.py`)

### 3.1 Model
- **Leg:** a single knee joint moving the shank, foot and fin. Anthropometry follows Winter / de Leva for an 80 kg, 1.79 m diver. The fin is 0.50 × 0.19 m with Cd 1.1.
- **Water:** the hydrodynamic knee moment combines drag, added mass and rigid inertia. Drag coefficient on the knee is 29.3 N·m·s²; the added-mass inertia is 9.51 kg·m², against 1.04 kg·m² of rigid inertia. Peak extension demand is about **123 N·m**.
- **Muscle:** a lumped Hill-type quadriceps (Fmax 5,699 N; moment arm 45 mm; force-length and force-velocity curves), driven by the paper's no-exo EMG.
- **Exoskeleton:** the paper's controller, implemented exactly (PD trigger and Eq. 1–4 at 200 Hz). It drives a 41 Hz motor loop, the clutch-spring pulley, a Bowden cable (efficiency 0.8) and an assumed 10 kN/m cable-plus-cuff stiffness.
- **Calibration:** one parameter, the transfer ratio **η = 0.89**, is fitted to the paper's −20.9% peak quadriceps result. Everything else is a prediction.

### 3.2 Results
| Metric | Model | Paper |
|---|---|---|
| Exo peak torque | 0.200 N·m/kg at 16.5% | ≈0.205 at ≈18% |
| Torque RMSE vs Fig. 10b | 0.029 N·m/kg | n/a |
| Peak quadriceps, assist on | −20.9% (fitted) | −20.9 ± 7.5% |
| Average quadriceps, assist on | −16.2% | −7.5 ± 13.1% |
| Peak timing, assist on | 18.6% | ≈23% |
| Quadriceps curve RMSE vs Fig. 10c | 0.037 | n/a |
| Peak quadriceps, assist off | +0.9% | +37.9 ± 23.2% |
| Implied quadriceps intensity | ≈39% of maximum voluntary contraction | not measured |
| PD trigger timing | 88.5% of previous kick (SD 0.35%) | ≈90% |
| Kicks for F_pk to settle within 5% | 7 | "until iteration completes" |

### 3.3 Force sweep (assist-on kinematics)
| F_pk (N) | Torque (N·m/kg) | Peak quad | Average quad | Torque delivered at knee < 15° | Peak motor torque (N·m) |
|---|---|---|---|---|---|
| 0 | 0.012 | −5.8% | −8.1% | 27.6% | 0.5 |
| 80 | 0.103 | −13.0% | −10.9% | 12.8% | 6.9 |
| 120 | 0.153 | −17.2% | −13.2% | 8.8% | 9.1 |
| **160** | **0.202** | **−21.3%** | **−15.9%** | **6.6%** | **11.3** |
| 200 | 0.250 | −25.4% | −18.5% | 5.4% | 13.5 |
| 240 | 0.297 | −29.4% | −20.9% | 4.7% | 15.7 |
| 320 | 0.393 | −37.4% | −25.9% | 4.0% | 20.1 |

Figures: `results/fig1_validation.png` to `fig5_trigger_robustness.png` and `results/knee_module.gif`.

---

## 4. Simulation B: interactive Knee Assist Lab (`knee_lab.html`)

A browser version of Simulation A, with the same equations and assumptions.

**Sliders:**
- F_pk and η
- the three key points
- θ_min, θ_slope and IMU noise
- cable stiffness, K and motor bandwidth
- an alternative quadriceps-EMG threshold controller (threshold a_th and latency)

**Live outputs:**
- an animated leg and cable
- quadriceps activation vs the paper
- exo torque vs Fig. 10b
- the controller time series
- the Eq. 4 force iteration
- motor torque against its 8 and 16 N·m limits
- summary tiles: quadriceps change, misplaced torque, over-assist, peak cable force, motor margin, trigger phase, kicks to converge

To open it, double-click `knee_lab.html`. An online copy is at https://claude.ai/artifact/J8i5cbj3HBVPZFZUtteVvu and needs a Claude sign-in.

---

## 5. Simulation C: OpenSim + Moco musculoskeletal model (`opensim_knee/`)

### 5.1 Model (`build_model.py` creates `knee_exosuit.osim`)
- **Software:** OpenSim 4.5.2 with Moco (CasADi + IPOPT solver), conda env `opensim`.
- **Posture and gravity:** diver prone; gravity off, because the diver is trimmed neutral with the BCD.
- **Bodies:** thigh (fixed) → knee pin joint `knee_angle` → shank → foot → fin, with welded added-mass bodies for the water. These are 3.4 kg on the shank and 14.1 kg on the fin.
- **Drag:** `ExpressionBasedCoordinateForce` with −29.3·q̇·√(q̇² + 0.0004).
- **Muscles:** 9 DeGroote-Fregly muscles with Rajagopal 2016 strengths, rigid tendons, and slack lengths recalculated for this geometry:

| Muscle | Fmax (N) | Moment arm (mm) |
|---|---|---|
| Rectus femoris | 1169 | 45 (quad wrap) |
| Vastus lateralis | 1871 | 45 |
| Vastus medialis | 1294 | 45 |
| Vastus intermedius | 1365 | 45 |
| Biceps femoris LH | 896 | 36–61 |
| Biceps femoris SH | 804 | 36–61 |
| Semitendinosus | 410 | 32–76 |
| Gastrocnemius medialis | 1558 | 29–46 |
| Gastrocnemius lateralis | 683 | 29–46 |

- **Exo:** 1.4 kg of leg-worn parts. The Bowden cable is a `PathActuator` (0–400 N, pull only) running over a 99.01 mm "continuum structure" wrap cylinder. **The model's cable moment arm is 99.0 mm across 10–90°, matching the paper's 99.01 mm.**
- **Simulation method:** one periodic kick per case. Track the paper's knee angle (weight 100) while minimizing squared muscle excitation. The cable force is prescribed from Fig. 10b (assist on) or set to 10 N (assist off). **No EMG is used as input.**

### 5.2 Solver quality
All 11 cases converged. Knee tracking RMSE was 0.8–1.6°, and the reserve torque RMS was 0.01–0.02 N·m, so the muscles do essentially all the work.

### 5.3 Results: assist on vs no exo
| Muscle | OpenSim peak | OpenSim avg | Paper peak | Paper avg |
|---|---|---|---|---|
| Quadriceps | −0.8% | −57.0% | −20.9 ± 7.5%* | −7.5 ± 13.1% |
| Rectus femoris | −7.9% | −60.8% | −28.8 ± 7.6%* | −14.6 ± 13.6% |
| Vastus lateralis | +2.4% | −54.4% | −21.8 ± 13.4% | −7.0 ± 15.1% |
| Vastus medialis | +2.1% | −55.2% | −5.8 ± 10.6% | −2.0 ± 12.7% |
| Hamstrings | −35.5% | −37.2% | +7.1 ± 30.7% | +0.9 ± 18.0% |
| Gastrocnemius† | −38.5% | −44.3% | −20.9 ± 6.8% | −20.6 ± 5.3%* |

† The ankle is fixed in the model, so only the gastrocnemius's role as a knee flexor is included. Its numbers are not comparable to the paper.

**Where the quadriceps peak sits:**
- **Strike-phase peak (8–50%):** 1.00 with no exo, 0.42 with assist on (**−57.6%**).
- **Reversal at maximum flexion (92–8%):** 0.83 with no exo, 0.99 with assist on.

The quadriceps has to brake and reverse the fin plus about 14 kg of water moving with it. The paper's profile gives only about 0.04 N·m/kg at that point, so with assist on the overall peak moves to the reversal. That is why the "overall peak" changes so little (−0.8%).

### 5.4 Exo effect at identical (assist-on) kinematics, relative to cable force = 0
This isolates the exo's effect from the kinematic changes.

| Case | Strike-phase peak | Reversal peak | Average |
|---|---|---|---|
| 80 N | −13.7% | −1.8% | −10.2% |
| **160 N (paper)** | **−29.3%** | **−3.9%** | **−21.8%** |
| 240 N | −44.7% | −5.9% | −32.9% |
| 320 N | −60.6% | −8.1% | −43.6% |
| 160 N, onset 5% earlier | −21.2% | −7.9% | −21.0% |
| 160 N, onset 10% earlier | −11.1% | −12.8% | −18.7% |
| 160 N, onset 15% earlier | −3.5% | −15.4% | −15.5% |

Figure: `opensim_knee/results_opensim/opensim_results.png`. Full tables are in `REPORT_opensim.md`.

---

## 6. Paper vs both models

| Quantity | Paper | Python model | OpenSim model | MuJoCo model (§12) |
|---|---|---|---|---|
| Exo moment arm | 99.01 mm | 99.01 mm (input) | **99.0 mm (emerges from the geometry)** | 99.01 mm (cable routing radius, input) |
| Exo peak torque | ≈0.205 N·m/kg at 18% | 0.200 at 16.5% (controller sim) | prescribed from paper | **0.205 at 18%** (controller + motor + clutch + cable in the loop) |
| No-exo quadriceps peak timing | ≈18% | from EMG (input) | **≈20% (predicted)** | knee-extensor torque peak ≈22% (predicted) |
| Quadriceps peak, assist on vs no exo | −20.9 ± 7.5% | −20.9% (fitted) | −29.3% strike phase at the same kinematics; −57.6% strike phase vs no exo | −19.1% extensor torque at the same kinematics; −54.8% with each condition's kinematics |
| Quadriceps average, assist on vs no exo | −7.5 ± 13.1% | −16.2% | −21.8% at the same kinematics; −57.0% vs no exo | −26.9% at the same kinematics; −59.9% vs no exo |
| Quadriceps peak, assist off vs no exo | +37.9 ± 23.2% (n.s.) | +0.9% | +1.3% | −23.6% (kinematics only; no added drag from the hardware) |
| Air cost, assist on vs no exo | −22.7 ± 10.0% | not modelled | not modelled | not modelled |

**How to read this:**
- **Where both models agree with the paper:** the exo geometry (99 mm), the timing of the quadriceps demand, and a strike-phase quadriceps reduction of about 20–30% at 0.2 N·m/kg.
- **What neither model reproduces:** the paper's assist-off increase. That increase came from the divers changing how they kicked, which neither model simulates.
- **Why OpenSim's no-exo comparison overshoots:** each OpenSim condition tracks its own measured knee motion. With assist on, that motion is smaller and slower, so the model's water drag falls a lot. In the pool, the divers held their speed by shifting work to the hip and ankle, which are fixed in this model. The same-kinematics comparison (§5.4) is the fair estimate of the exo's own effect.

---

## 7. Threshold values for the controller

| # | Threshold | Recommended value | Evidence |
|---|---|---|---|
| T1 | Knee-angle trigger window | θ_min **45°**, θ_max **75°** | Paper; 0% missed kicks in simulation |
| T2 | Trigger slope | 0 < Δθ (2 samples at 200 Hz) < **1°** | Paper; fires at 88.5% of the kick, SD 0.35%. Robust up to σ = 1° IMU noise. 0.5° starts missing kicks at σ = 1.5° |
| T3 | Minimum cycle time | **1.0 s** | Paper; no double triggers |
| T4 | Peak assist torque | **0.2 N·m/kg** (160 N cable at 99 mm) | Paper; Python −21% peak; OpenSim −29% strike peak. Roughly linear up to 0.4 N·m/kg, with no saturation in either model, so the ceiling must be found experimentally |
| T5 | Assist timing | Torque peak at **≈20% of the kick**; onset at MKF (0%); end by **≈45%** | Paper; OpenSim timing sweep. Shifting 5% earlier is neutral, 10–15% earlier is worse |
| T6 | EMG-based alternative onset | Quadriceps EMG > **0.40 × no-exo peak** (≈0.23 in paper units). Assist window −2% to 40% of the kick (knee ≈61° → 15°) | Python sweep, 60 ms latency. Strike-phase quadriceps −17.9%; 0.4% of torque misplaced |
| T7 | Knee extension cut-off | Release before the knee reaches **≈15°** | Paper reports compression discomfort when force is applied near full extension. Python: 6.6% of impulse lands below 15° at 160 N |
| T8 | Force-iteration gain | K = 30 N/deg; about 7 kicks to settle if the stiffness is 10 kN/m | Python; convergence speed depends on the real cable and cuff stiffness, which needs measuring |

---

## 8. Design loads for SolidWorks

From the Python controller simulation, steady state, 160 N target, kick-to-kick variability included:

| Quantity | Value | Note |
|---|---|---|
| Peak cable force | **221 N** (99th percentile 203 N) | Design the cable, load cell and cuffs for at least 250 N |
| Peak knee assist torque | 21.9 N·m | |
| Peak motor output torque | **12.0 N·m** | Above the 8 N·m rated torque, within the 16 N·m peak. Check duty cycle and heating |
| Motor-limited cable force | 147 N rated / 294 N peak | Assumes Bowden efficiency 0.8 |
| Peak pulley speed | 21.8 rad/s | Return-to-baseline stroke |
| Cable excursion per kick | 116 mm | ≈153° of pulley rotation (43.5 mm radius) |
| Peak mechanical power | 26 W | |
| Depth rating (paper) | 0.5 MPa (50 m) | |

---

## 9. Assumptions and limitations

**Inputs not in the paper (to replace with measurements):**
- cable + cuff + soft-tissue stiffness: 10 kN/m
- spring pretension: 10 N
- Bowden efficiency: 0.8
- fin size and Cd
- added-mass coefficients
- kick variability: 6% in period, 4% in amplitude
- EMG + actuator latency: 60 ms
- muscle parameters from generic models (gait2392 / Rajagopal)

**Structural limits:**
- Both models are knee-only. The thigh, hip and ankle are fixed, and the fin is rigid and in line with the shank.
- Hydrodynamics use only relative knee rotation. Real flow depends on thigh motion and swimming speed.
- The Python model is EMG-driven, with one fitted parameter (η). The OpenSim model is purely mechanical, with no EMG input.
- The exo force in OpenSim is prescribed, not produced by a controller in the loop.
- Neither model predicts air consumption.
- The paper has six divers (EMG n = 5) with large SEMs. Many of its comparisons are not significant.

---

## 10. Suggested next experiments

1. **Bench:** measure the cable + cuff stiffness (N/mm) and Bowden efficiency, then put them in `ACT` (Python) and the sliders (lab page).
2. **Bench:** test motor heating at 12 N·m peak and 30 kicks/min for 20 min.
3. **Pool:** sweep peak torque at 0.1 / 0.2 / 0.3 N·m/kg. The models predict a roughly linear quadriceps drop; look for where comfort or air cost stops improving.
4. **Pool:** test onset 0% vs 5% earlier. The models predict similar results; 10% earlier should be worse.
5. **Pool:** log the quadriceps EMG at maximum knee flexion (the reversal). OpenSim predicts it stays high even with assistance.
6. **Controller:** check the EMG threshold of 0.40 × no-exo peak offline against recorded EMG before closing the loop.

---

## 11. Files and how to run them

```
Knee Exoskeleton Simulation\
├── RESEARCH_SUMMARY.md        this file
├── knee_exo_sim.py            Simulation A (Python digital twin)
├── knee_lab.html              Simulation B (interactive, double-click)
├── model_data.json            Digitized paper curves (Fig. 10) + model constants
├── results\                   Simulation A outputs (REPORT.md, results.json, fig1–fig5, knee_module.gif)
├── opensim_knee\              Simulation C
│   ├── build_model.py         Builds knee_exosuit.osim / knee_no_exo.osim
│   ├── run_moco.py            Moco study, comparisons, sweeps
│   ├── run_opensim.bat        Double-click to run the full study (~3–5 min)
│   ├── view_simulation.py/.bat  3D playback in the OpenSim (Simbody) viewer
│   ├── README.md
│   └── results_opensim\       REPORT_opensim.md, opensim_results.json/.png, model_*.osim, solution_*.sto
└── MuJoCo Simulation\              Simulation D (3D hardware simulator, see §12 and its README.md)
    ├── run_sim.bat            Double-click: interactive 3D simulator
    ├── run_bench.bat          Double-click: benchtop moment-arm rig (paper Fig. 6a)
    ├── check_sim.bat          Double-click: validation checks + mini study (~2.5 min)
    ├── setup_env.bat          Recreates the `mujoco` conda env on another PC
    ├── exo_params.py, make_parts.py, build_scene.py, exo_controller.py, exo_sim.py, run_sim.py, run_bench.py, check_sim.py
    ├── meshes\                STL for every part (swap in SolidWorks exports with the same names)
    └── results_mujoco\        REPORT_mujoco.md, results_mujoco.json, mujoco_results.png, demo_*.mp4
```

| Task | How |
|---|---|
| Run the Python simulation | `python knee_exo_sim.py` (needs numpy, scipy, matplotlib) |
| Interactive simulation | Double-click `knee_lab.html` |
| Run the OpenSim study | Double-click `opensim_knee\run_opensim.bat` (add `--quick` for the 3 main cases only) |
| Watch the OpenSim motion in 3D | Double-click `opensim_knee\view_simulation.bat` and pick a case. Not yet confirmed working on this PC |
| Open in the OpenSim desktop app | Install OpenSim 4.5 GUI from simtk.org. **File > Open Model** `model_assist_on.osim`, then **File > Load Motion** `solution_assist_on.sto` |
| Interactive 3D hardware simulation | Double-click `MuJoCo Simulation\run_sim.bat` (controls in §12 and `MuJoCo Simulation\README.md`) |
| Benchtop moment-arm rig | Double-click `MuJoCo Simulation\run_bench.bat` |
| MuJoCo validation study | Double-click `MuJoCo Simulation\check_sim.bat` → `MuJoCo Simulation\results_mujoco\REPORT_mujoco.md` |

OpenSim Python environment: `%USERPROFILE%\miniconda3\envs\opensim` (Python 3.11, OpenSim 4.5.2).
MuJoCo Python environment: `%USERPROFILE%\miniconda3\envs\mujoco` (Python 3.11, MuJoCo 3.14, conda-forge).

---

## 12. Simulation D: MuJoCo 3D hardware simulation (`MuJoCo Simulation\`)

### 12.1 Why MuJoCo
The goal was an Isaac-style interactive simulator of the hardware itself. Isaac Sim needs about 32 GB RAM and an RTX 4080-class GPU; this laptop has 16 GB and an RTX 4060 Laptop GPU.

**Alternatives considered:**
- **Webots:** a polished robot editor, but cables are weak.
- **CoppeliaSim:** no native water or cable model.
- **MATLAB Simscape Multibody:** a license is needed, and it is not real-time interactive.
- **Gazebo:** Linux/WSL only.

**Why MuJoCo fits this device:**
- It runs at real time on the CPU (the simulation runs at 3× real time headless).
- It has wrapping tendons, which model the Bowden cable.
- It has a fluid model covering drag, lift and added mass.
- It has gear-coupling constraints for the planetary reducer.
- Joint limits model the one-way clutch.
- Its interactive viewer offers sliders, live plots, perturbation, pause and slow motion.

### 12.2 What is in the scene
- **Diver:** 80 kg / 1.79 m, prone, in a 0.457 m/s flow (swimming in place), wearing a BCD and cylinder.
- **Exosuit:** the full bilateral suit.
- **Actuation system, back-mounted, ×2:** waterproof capsule, Li-ion battery, motor driver, STM32 board, Lemo ports, BLDC motor, 6:1 planetary gearbox (sun/planets/ring), driving disc, cable pulley with driven block, end stop, spiral torsion spring, cover.
- **Transmission:** Bowden sheath and inner cable.
- **Leg-worn parts:** TPU thigh/shank cuffs with buckled straps, a 20-module continuum structure, THK linear guide with slider, Futek load cell, Xsens IMUs.
- **Dynamic Waist Strap:** belt with wire loops.

Every part has a label (F11) and an exploded view (F12 / slider). Part dimensions not given in the paper were taken from Figs. 2–4 and are marked [ASSUMED] in `exo_params.py` / `make_parts.py`.

### 12.3 Physics
- **Bowden cable:** a one-way 10 kN/m series spring with capstan friction (η = 0.8). The leg tendon wraps a 99.01 mm cylinder at the knee, so the assist torque comes from the cable geometry.
- **Clutch:** the pulley's joint limit relative to the driving disc. The disc can push the pulley to spool, and the pulley can always run ahead. Rubber-sleeve compliance is about 0.16° at load.
- **Motor:** a 41 Hz position loop with velocity feed-forward, a 16 N·m limit and a torque–speed line.
- **Diver:** the hip and knee follow the paper's Fig. 10a kinematics through torque servos, with MuJoCo's fluid forces acting on the leg and fin.
- **Muscle reading:** the knee servo torque is read as the knee-extensor "muscle" demand.
- **Controller:** the paper's algorithm at 200 Hz (PD trigger, Eq. 1–4), fed by simulated IMUs (+0.3° noise) and the load cell.

The MuJoCo water load is consistent with Sim A without any calibration: the no-exo knee-extension demand peaks at 84 N·m at 20%, against Sim A's 79 N·m.

### 12.4 Results (`check_sim.py`; 50 s runs, last 6 kicks)
| Check | MuJoCo | Paper / earlier models |
|---|---|---|
| Bench moment arm, 10–70° | 99.01 mm | 99.01 ± 2.99 mm (set by the routing radius, so this verifies the force path) |
| Planetary ratio (rotor/disc) | 6.000 | 6:1 |
| Peak assist torque | **0.205 N·m/kg at 18%** | ≈0.205 at ≈18%; Sim A 0.200 at 16.5% |
| PD trigger | 89.3% of the kick (SD 0.29%) | ≈90%; Sim A 88.5% |
| Kicks for the force iteration to converge | ≈12 (K = 30 N/deg against ≈7.6 N/deg of real cable stiffness per pulley degree) | Sim A 7 |
| Peak cable force | 166 N | Sim A 221 N (worst kick) |
| Motor torque in the assist window | 11.4 N·m | Sim A 12.0 N·m; rated 8, peak 16 |
| Motor in the return stroke (5% of the cycle, ≈150° of pulley travel) | saturates at 16 N·m for a few ms per kick | not reported. **New design point:** the return stroke, not the assist, sets the peak motor demand |
| Knee-extensor torque, assist on vs no exo (same kinematics) | −19.1% peak, −26.9% avg | paper −20.9 ± 7.5% peak quad EMG |
| F_pk 80 / 160 / 240 N (same kinematics) | −7 / −19 / −32% peak | roughly linear, no saturation (agrees with Sims A and C) |
| Onset 5% / 10% earlier | −19 / −20% peak, −33 / −34% avg | MuJoCo: slightly better average offload. OpenSim (§5.4): 10% earlier cut the strike-phase offload from −29% to −11%. The models disagree, so test it in the pool (§10, item 4) |
| Battery use, assist on | 0.24 Wh/min per side → ≈8.8 h on 124.8 Wh | not reported |

### 12.5 Limitations
- The muscle is a net knee servo, so it does not separate co-contraction and it is not EMG.
- The continuum modules are kinematic: the moment arm is the routing radius, not an emergent property of the modules. The OpenSim model (§5) is the one where it emerges.
- The ankle is fixed and the fin is rigid.
- The hip trajectory shape is assumed.
- The model does not predict air consumption.
- The return-stroke saturation depends on the assumed rotor inertia and no-load speed. Measure both on the bench.

### 12.6 Next steps this model enables
- Replace `meshes\*.stl` with SolidWorks exports (same names) to check fit and clearances with the real geometry.
- Put measured cable/cuff stiffness, Bowden efficiency, rotor inertia and spring pretension into `exo_params.py`, then rerun `check_sim.bat`.
- Try a slower return stroke (e.g. 10% of the cycle instead of 5%) to keep the motor under 16 N·m.
