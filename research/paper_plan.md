# Paper plan

The plan for a simulation-only paper. It draws on the project's existing data (the Wu 2025 rebuild, Simulations A–D) and the four semiconductor experiments (E1–E4). Hardware validation is a separate study and is out of scope here.

## Working title (pick one)

1. *Which electronics matter? Closed-loop simulation of sensing and motor-drive choices for an underwater knee exoskeleton*
2. *From pool results to parts: a simulation-based electronics specification for a cable-driven diving exoskeleton*

## Contribution in three lines

1. **An open, reproducible rebuild** of the only published powered *knee* exoskeleton for divers (Wu et al., T-RO 2025) in four models. The rebuild matches the paper's moment arm, assist torque and timing, trigger point, and the size of the quadriceps offload.
2. **Closed-loop experiments that rank the electronic choices.** These are not datasheet comparisons:
   - the load-cell ADC rate can silently break force control;
   - the inverter must be sized for 30 A of phase current, not the battery current;
   - GaN saves about 7% of battery power;
   - IMU mounting matters and IMU grade does not;
   - 12–14 encoder bits are enough.
3. **Positioning against the 2023–2026 landscape:** three research devices (the Wu knee exoskeleton, the PEAKED hip suit, the DiveMate hip exoskeleton), no commercial underwater exoskeleton, and the land knee-exoskeleton evidence.

**Venue:** not chosen. The scope fits a sensors or robotics journal (e.g. *Sensors*, *IEEE Access*) or a conference such as OCEANS, BioRob or ICORR. None of these were checked for scope, page limits or fees.

## Outline: claim → evidence

| § | Claim | Evidence | Where | Ready? |
|---|---|---|---|---|
| 1 Intro | Gas supply limits dive time; assistive devices cut air use by 22.7% (knee, Wu), 29.8% (hip, PEAKED) and 47.0% net (hip, DiveMate). The three use different metrics, so they are not on one scale. | Published results | `papers_underwater_swimming.md` §1–2; `market_underwater_diving.md` | Yes |
| 1 Intro | No underwater exoskeleton is on sale. Divers buy propulsion (DPVs, wearable thrusters). | Market scan | `market_underwater_diving.md` Q1; landscape report | Yes |
| 2 Related | Land knee exoskeletons cut quadriceps EMG by about 11–45%. No knee-exoskeleton metabolic meta-analysis exists for 2022–2026. Simulation-trained exoskeleton controllers have emerged (e.g. Luo 2024). | Literature tables | `papers_knee_exo_control.md` | Yes |
| 2 Related | Tool choice: MuJoCo, OpenSim and others for cables and water. Isaac is infeasible on this hardware. No underwater kick dataset exists. | Tool and dataset survey | `models_datasets_tools.md` | Yes |
| 2 Related | Prior art: SIAT CN117382853B (closest), PKU CN115674162B, plus open-source drives (ODrive, VESC, moteus, OpenExo). | Patent and open-source scan | `hackathons_opensource_patents.md` | Yes |
| 3 Methods | Device and controller as published: PD trigger 45–75°, Eq. 1–4, K = 30 N/deg, 160 N. | Wu 2025 (CC BY 4.0, so its figures may be reused with credit) | `../RESEARCH_SUMMARY.md` §1–2 | Yes |
| 3 Methods | Simulation D: diver, suit, motor, 6:1 gearbox, clutch, Bowden cable, water forces, paper controller at 200 Hz. | Model description | `../RESEARCH_SUMMARY.md` §12; `../MuJoCo Simulation/README.md` | Yes |
| 3 Methods | Chip models (sinc^N ADC, complementary-filter IMU with real segment accelerations, quantised encoder, charge-based inverter losses with a thermal network); paired 120 s runs. | Harness | `experiments/REPORT_experiments.md` "Method" | Yes |
| 4.1 Validation | Reproduces the published moment arm (99 mm, which emerges from the geometry in OpenSim), the torque profile (0.205 N·m/kg at 18%) and the trigger point (89.3% vs ≈90%). The −19.1 to −29% offload against the −20.9% quadriceps EMG is **not** validation: it depends on the water load (gap 1), and the divers changed their kick. | Sims A, C, D; landscape report §"power balance" | `../RESEARCH_SUMMARY.md` §6, §12.4; `reports/…landscape.md` Table 2 | Yes, as a conditional claim |
| 4.2 E1 | Phase current peaks at 30 A (the plan said ≥10 A). GaN cuts inverter loss about 3–5× and battery power by 7%. In water the capsule stays within 1 °C of the water and junctions run ≤4 °C (GaN) to ≤16 °C (Si) above it up to 100 kHz; the bench in still air is the thermal worst case. | E1 | `experiments/REPORT_experiments.md` E1; `results/fig_e1_power_stage.png` | Yes, see gaps 1, 3 and 4 |
| 4.3 E2 | HX711 at 10 SPS drives the cable to 259 N (target 160 N, over the 250 N design load) while the *reading* looks right. ≥320 SPS matches an ideal sensor. Cold zero drift (−2.5% force) outweighs noise. | E2 | E2 section; `fig_e2_loadcell_adc.png` | Yes, see gap 2 |
| 4.4 E3 | IMU grade has no effect (1.09° for all five chips). The leg's own acceleration sets the error. A 5° soft-tissue error cuts the assist by 10% and widens the trigger spread ten-fold. | E3 | E3 section; `fig_e3_imu_trigger.png` | Yes, see gap 2 |
| 4.5 E4 | 14 bits adds no chatter, 12 bits is fine, 8 bits costs 13% more energy. The 200 Hz command steps cause more chatter than quantisation does. | E4 | E4 section; `fig_e4_encoder.png` | Yes |
| 5 Discussion | Parts table for the hardware study (driver ≥30–40 A, GaN at ~40 kHz, ADC ≥320 SPS with in-water re-zero, rigid IMU mounts with τ 1–2 s, encoder ≥12 bits, interpolate the command). | E1–E4 | `REPORT_experiments.md` summary table | Yes |
| 5 Discussion | Hip vs knee assist: DiveMate (hip) reports bigger air savings, and divers changed their kinematics under assistance; a fixed-kinematics model cannot capture this. | Literature | `papers_underwater_swimming.md` §1, §6 | Yes |

## What the paper must not claim

These follow from the landscape report's Table 12 and conclusion:
- **"First underwater exoskeleton."** PKU's own 2018/2020 suits, IHMC's 2004 concepts and SIAT's PEAKED came earlier. At most, Wu 2025 is the first knee exoskeleton for diving with air-consumption outcomes.
- **A new architecture.** Granted patents from SIAT, PKU and USTC cover waterproof motors pulling cables to the knee, hip and ankle.
- **Air savings,** or that knee assist beats hip assist. DiveMate's hip device reports −47.0% net gas, against Wu's −22.7%.
- **Validation from the EMG agreement** (see 4.1).

Citation fixes:
- **Wu 2025 pages:** cite 6364–6383, after checking IEEE Xplore (Crossref says 6383; the project files say 6381).
- **Wu 2025 first author:** Xianda Wu.
- **PEAKED:** cite IEEE T-RO 41:2127–2143 (2025) for the results. The Science Robotics 2026 item is a Focus (perspective) piece.
- **DiveMate:** −47.0% is a pool result (n = 7). The 30 m lake dive was a feasibility test with two divers.

## Figures and tables

| # | Content | Source |
|---|---|---|
| Fig. 1 | Simulation D scene: diver, suit and actuator in exploded view | Still frame from `../MuJoCo Simulation/results_mujoco/demo_actuator_exploded.mp4` or a viewer screenshot *(to make)* |
| Fig. 2 | Validation: assist torque, trigger and offload vs the paper | `../MuJoCo Simulation/results_mujoco/mujoco_results.png` |
| Figs. 3–6 | E1–E4 | `experiments/results/fig_e1…e4_*.png` |
| Table 1 | Landscape: underwater devices and land knee exoskeletons | Landscape report |
| Table 2 | Paper vs models | `../RESEARCH_SUMMARY.md` §6 |
| Table 3 | Electronics recommendations | `REPORT_experiments.md` summary |

## Gaps to close before writing (most important first)

1. **Water load uncertainty, about 2×.** The knee drag (29.3 N·m·s²) and added inertia (9.51 kg·m², i.e. Ca ≈ 1.0) come from a flat-plate fin.
   - **The power check says the load is too high:** the drag alone dissipates about 85 W for two knees, against about 38 W of total mechanical output inferred from the literature (`papers_underwater_swimming.md` §4–5).
   - **Measured kinematics would push it the other way:** they would raise the peak demand.
   - **Action:** rerun the simulations across k = 15–30 N·m·s² and added inertia 5–9.5 kg·m², plus a viscous (linear) load law, which Vanderbilt measured at the hip. Report the offload and the E1 currents and battery life as bands. The 30 A peak occurs in the return stroke (at the motor torque limit), so it should hold, but check.
   - **Optional extension:** a 22 N·m hip-assist case in the same water model, to test the knee-versus-hip question DiveMate raised.
2. **Single seed.** Every comparison is paired on one kick sequence. The large effects (HX711 at 10 SPS, soft tissue) are clearly real; the small ones (+2% at 80 SPS, −2.5% cold drift) need about 5 seeds and a confidence interval.
3. **Motor parameters are inferred** (Kt, R and the copper-loss constant from Sim D; L = 100 µH and 7 pole pairs assumed). Either get the paper's motor datasheet, or state these as assumptions and add a ±30% sensitivity for R and L.
4. **Two battery-life numbers.**
   - **Sim D:** about 8.8 h per side (0.24 Wh/min), averaged over the whole run.
   - **E1:** 6.6–7.1 h, from the last 20 kicks at full force, plus inverter and ripple losses.
   - **Likely cause:** Sim D's average includes the roughly 12 ramp-up kicks at lower force. Verify this, then quote E1's steady-state value.
5. **Thermal resistances are assumed** (board-to-wall 2 K/W, still-air h = 10). One bench measurement of capsule temperature would anchor the bench-in-air case (56–66 °C), which matters for the battery.
6. **Scope of claims.** No model predicts air consumption, so the paper must claim muscle and torque demand and electronics behaviour only, not air savings. The IMU model is 1-D and the torso is fixed, so state that real segment accelerations will be larger.
7. **Novelty check.** Before submission, run a targeted search for prior sensor or motor-drive specification studies on underwater or swimming exoskeletons. None turned up in this round, but nobody searched for exactly that.
