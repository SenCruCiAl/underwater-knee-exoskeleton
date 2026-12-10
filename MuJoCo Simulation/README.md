# Simulation D: MuJoCo 3D hardware simulation

An interactive 3D simulator of the underwater knee exoskeleton from Wu et al., *IEEE T-RO* 41 (2025). It shows the full bilateral exosuit on a diver doing flutter kicks in a 0.457 m/s flow. Every mechanical part moves under physics, and the paper's controller runs in the loop.

MuJoCo was chosen over Isaac Sim because it runs comfortably on this laptop (Ryzen 7 8845HS, RTX 4060 Laptop, 16 GB RAM), at real time with headroom. It has the features this device needs:
- tendons that wrap around geometry (the Bowden cable)
- a fluid model (drag, lift and added mass of the fin and leg)
- gear-coupling constraints (planetary reducer)
- joint limits (the one-way clutch)
- an interactive viewer with sliders, perturbation, pause and slow motion

## Run it

| What | How |
|---|---|
| Interactive simulator | double-click `run_sim.bat` |
| Benchtop moment-arm rig (paper Fig. 6a) | double-click `run_bench.bat` |
| Headless validation + mini study (~2.5 min) | double-click `check_sim.bat` → `results_mujoco\REPORT_mujoco.md` |
| Record a video | `run_sim.bat --record out.mp4 --seconds 20 --camera actuators --explode 1 --labels "actuator parts"` |
| First-time setup on another PC | double-click `setup_env.bat` (creates the `mujoco` conda env) |

Ready-made videos are in `results_mujoco\`: `demo_overview.mp4`, `demo_knee.mp4` and `demo_actuator_exploded.mp4`.

## Controls (viewer)

| Input | Action |
|---|---|
| **Right panel → Control** | `SET_*` sliders: mode (0 no exo / 1 assist off / 2 assist on), F_pk target, assist-onset shift, kinematics (paper per mode / fixed assist-on), kick variability, IMU noise, exploded view, capsule opacity |
| F9 | cycle mode: No exo → Assist off → Assist on |
| F10 | cycle camera: free, overview, knee close-up, actuators, side, from behind (picks matching labels) |
| F11 | part labels: leg parts / actuator parts / diver gear / off |
| F12 | exploded view on/off |
| F8 | live plots on/off |
| `[` `]` | F_pk −/+ 20 N |
| Space / Backspace | pause / reset |
| `-` `=` | slower / faster (real-time factor, top of the viewer) |
| `0` `1` `2` | hide/show the diver / exo hardware / capsule shells (geom groups) |
| Tab | show the left panel (rendering options: tendons, contact forces, frames, transparency...) |
| Mouse | left-drag rotate, right-drag pan, scroll zoom, double-click select, **Ctrl + right-drag push a body** |

**HUD (top left):** mode, knee angle measured by the simulated IMUs, load-cell force, exo torque, knee-extensor muscle torque, motor torque against its 8 / 16 N·m ratings, clutch state, controller phase and T*, PD-trigger phase, force at the three key points (Eq. 4), and battery. The bottom lines compare the last kicks in each mode against NO EXO.

**Live plots (bottom):**
1. Exo torque vs kick phase: this kick, last kick, and the paper's Fig. 10b.
2. Knee muscle torque per mode.
3. Cable force over the last 4 s, against the F_pk target.
4. Motor torque over the last 4 s, against the rated and peak limits.

## What is modelled

| Part (paper) | MuJoCo representation |
|---|---|
| CNC aluminium capsule, lid, cover, Lemo ports, magnetic switch, rotary seal | meshes / primitives on the back mounting frame (semi-transparent; opacity slider) |
| Li-ion battery 48 V 2600 mAh, motor driver, STM32H743 board | primitives inside the capsule; battery state of charge from motor electrical power |
| BLDC motor + 6:1 planetary reducer (sun 12 T, 3 × planet 24 T, ring 60 T fixed) | rotor, sun and planets are real joints coupled by gear constraints (measured ratio 6.000); motor torque acts at the output |
| Driving disc + driving block, cable pulley (r = 43.5 mm) + driven block, end stop | the clutch is the pulley's joint limit relative to the disc. The disc can push the pulley to spool, and the pulley can always run ahead (one-way clutch). The end stop is the disc's joint limit |
| Pretensioned spiral torsion spring | fixed-tendon spring between the capsule and the pulley (≈0.435 N·m, 10 N cable pretension) |
| Bowden cable + sheath | sheath = tendon routed capsule → hip → thigh; inner cable = a tendon from the sheath terminal, wrapped on a 99.01 mm cylinder at the knee, to the load cell. Tension = a one-way series spring (10 kN/m) with capstan friction (η = 0.8) |
| Continuum structure (20 rotation-limited modules, 304-steel brackets, plate springs, Ø5 mm Cu shafts) | kinematic bodies placed every frame on the cable's wrap path (13 mm pitch → 7.5° per hinge on the 99 mm arc) |
| THK SSEBW9-200 linear guideway + slider | rail on the thigh cuff; the slider rides at the chain's end and takes up the sliding motion |
| Futek LSB 210 load cell | at the chain end on the shank cuff; reads the cable tension |
| Xsens thigh/shank IMUs | site orientation sensors; the controller's knee angle is thigh pitch − shank pitch + noise |
| TPU thigh/shank cuffs with 3 buckled straps | meshes |
| Dynamic Waist Strap | belt + wire loops to the thigh cuffs (front loop shortens as the hip flexes, back loop lengthens) |
| Diver, BCD, cylinder, fins (0.50 × 0.19 m) | 80 kg / 1.79 m diver. The hip and knee follow the paper's measured kinematics (Fig. 10a) via torque servos, in water (MuJoCo ellipsoid fluid model, 996.5 kg/m³, 0.457 m/s flow) |

The controller is the paper's algorithm at 200 Hz:
- PD-point trigger: 45° < θ < 75°, slope 0–1°, T_min 1 s
- Eq. 1 cycle-time estimate
- Eq. 2 phase variable
- Eq. 3 motor-position profile through key points at 10, 30 and 55% of the control cycle
- Eq. 4 force iteration, K = 30 N/deg

The motor runs a 41 Hz position loop with velocity feed-forward, saturates at 16 N·m and follows a linear torque–speed line.

## Results (`check_sim.py`, 50 s per run, last 6 kicks)

| Check | MuJoCo | Paper / earlier models |
|---|---|---|
| Moment arm, bench rig 10–70° | 99.01 mm | 99.01 ± 2.99 mm (set by the cable routing radius: this checks the force path, it is not a prediction) |
| Planetary ratio | 6.000 | 6:1 |
| Peak assist torque | **0.205 N·m/kg at 18 %** | ≈0.205 at ≈18 % |
| PD trigger | 89.3 % of the kick (SD 0.29 %) | ≈90 %; Sim A 88.5 % |
| Peak cable force | 166 N | 160 N target; Sim A 221 N |
| Motor torque in the assist window | 11.4 N·m (above 8 rated, within 16 peak) | Sim A 12.0 N·m |
| Motor in the 5 %-cycle return stroke | saturates at 16 N·m for a few ms per kick | not reported |
| Knee-extensor torque, assist on vs no exo, **same kinematics** | **−19.1 % peak, −26.9 % avg** | paper −20.9 ± 7.5 % peak quad EMG; Sim A −21 % (fitted); OpenSim −29 % strike |
| Same, with the paper's per-condition kinematics | −54.8 % peak | OpenSim −57.6 % (smaller, slower kicks need less torque) |
| F_pk 80 / 160 / 240 N (same kinematics) | −7 / −19 / −32 % peak | roughly linear, no saturation (as in Sims A and C) |
| Onset 5 / 10 % earlier | −19 / −20 % peak, −33 / −34 % avg | OpenSim: 5 % earlier neutral, 10 % earlier cut the strike-phase offload (−29 → −11 %). The models disagree, so test it in the pool |
| Battery use, assist on | 0.24 Wh/min per side → ≈8.8 h on 124.8 Wh | not reported |

Full tables: `results_mujoco\REPORT_mujoco.md`; plot: `results_mujoco\mujoco_results.png`.

## Assumptions to replace with measurements

These are the same as the earlier sims unless noted:
- cable + cuff stiffness 10 kN/m
- Bowden efficiency 0.8
- spring pretension 10 N
- rotor inertia 6e-5 kg·m²
- motor no-load speed 78 rad/s at the output
- motor constant (copper loss) and 3 W electronics
- hip trajectory shape (amplitude scaled by the paper's hip-ROM changes)
- clutch rubber-sleeve compliance
- part dimensions that the paper does not give (taken from Figs. 2–4)

**Other limits:**
- The muscle is a net knee servo, so it does not separate co-contraction and it is not EMG.
- The ankle is fixed and the fin is rigid.
- The continuum modules are kinematic: the moment arm comes from the routing radius, not from the module contacts.
- The model does not predict air consumption.

## Using your SolidWorks CAD later

`make_parts.py` writes every part as an STL in `meshes\`. To use real CAD:
1. Export each part from SolidWorks as STL in metres, using the same file names (e.g. `cable_pulley.stl`, `capsule_shell.stl`, `thigh_cuff.stl`).
2. Copy the files into `meshes\`.
3. Run `build_scene.py`.

Masses and inertias are set explicitly in `build_scene.py`. Change them there if the CAD gives better values.

## Files

| File | Role |
|---|---|
| `exo_params.py` | constants (paper values marked [PAPER], assumptions [ASSUMED]) + digitised curves from `model_data.json` (a copy of the one in the parent folder, so this folder can be shared on its own) |
| `make_parts.py` | procedural STL meshes for all parts |
| `build_scene.py` | writes `exo_diver.xml`, `exo_bench.xml`, `labels.json` |
| `exo_controller.py` | the paper's controller (ported from `..\knee_exo_sim.py`) |
| `exo_sim.py` | physics loop: cable, clutch, motor, servos, sensors, telemetry, visuals |
| `run_sim.py` | interactive viewer, HUD, plots, labels, video recorder |
| `run_bench.py` | benchtop rig viewer + headless sweep |
| `check_sim.py` | validation checks and study → `results_mujoco\` |
