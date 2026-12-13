# Hand-off to the editor: validation and reproducibility work (13 Dec 2026)

Repository: https://github.com/SenCruCiAl/underwater-knee-exoskeleton. All runs: Windows 11, Python 3.11.16,
MuJoCo 3.14.0, 4 workers. Intervals are 95 % *t* confidence intervals over seeds; *n* is the number of seeds.
The manuscript files in the repository were **not** changed (B7).

## 1. Status

| Task | Status | Note |
|---|---|---|
| A1 Waveform overlay vs. [8] | **Not done** | Needs the digitized curves from [8]; the author has deferred this. |
| A2 "36 W per knee" check | Done | Rerun gives ~34 W; sentence needs a small change (Sec. 5). |
| A3 Full E9 rerun | Done | Bit-identical to the stored results (2,825 values, max difference 0). |
| A4a E1 power-flow table | Done | No gap: the 3.00 W is the assumed control electronics, already in the text. |
| A4b GaN 100 ns dead time | Done | |
| A4c Continuous PI force loop | Done | One gain setting, 3 seeds. |
| A4d Fast-event IMU trigger | Done | Detector-level (offline on simulated kinematics), not closed loop. |
| A4e Joint sensitivity | Done | Full factorial, 27 cases, power stage only (Qrr × h × drag). |
| B1 Pinned environment, scripts | Done | `requirements.txt`, `reproduce.sh` (smoke/full), `run_experiments.bat` (smoke/full). Smoke test takes ~1 min. |
| B2 Determinism check | Done | `check_determinism.py`: 3 stored E5 cases, 51 values, max relative difference 0. |
| B3 SHA-256 checksums | Done | `research/experiments/results/SHA256SUMS` (25 files). |
| B4 README with run steps and expected numbers | Done | Root `README.md`. |
| B5 CITATION.cff, LICENSE | Done | The author chose MIT for the whole repository. |
| B6 Tag v1.0 | **Not done** | Waiting for the author's go-ahead. The Zenodo DOI must be minted from that tag. |
| B7 Replace manuscript files | **Not done** | Waiting for the final merged paper from the editor. |

## 2. Numbers produced

All files are under `research/experiments/results/`.

| Quantity | Value | n | File |
|---|---|---|---|
| A2 knee power, drag ×1, added mass ×1 | 33.64 ± 3.72 W | 3 | `e10_editor_tasks.json` → `A2` |
| A2 knee power, drag ×1, added mass ×0.65 | 34.47 ± 3.80 W | 3 | `e10_editor_tasks.json` → `A2` |
| A3 E9 rerun vs. stored, max relative difference | 0 (2,825 values, 165 runs) | – | `e9_revisions.json`, `e9_log.txt` (log identical) |
| A4a Si 20 kHz battery: mech + Cu + ripple + inverter + electronics | 6.42 + 7.43 + 1.07 + 1.12 + 3.00 = 19.04 W | 1 mission | `e10_editor_tasks.json` → `A4a` |
| A4a GaN 20 kHz battery | 6.42 + 7.43 + 1.07 + 0.37 + 3.00 = 18.29 W | 1 | same |
| A4a GaN 40 kHz battery | 6.42 + 7.43 + 0.27 + 0.54 + 3.00 = 17.66 W | 1 | same |
| A4a mean braking power discarded (not regenerated) | 3.08 W | 1 | same |
| A4a gearbox and clutch loss | not modeled | – | – |
| A4b GaN inverter loss at 40 kHz, 15 → 100 ns | 0.544 → 0.650 W | 1 | `e10_editor_tasks.json` → `A4b` |
| A4b GaN 40 kHz saving vs. Si 20 kHz, 15 → 100 ns | 7.25 → 6.69 % | 1 | same |
| A4b GaN 20 kHz saving vs. Si 20 kHz, 15 → 100 ns | 3.94 → 3.66 % | 1 | same |
| A4c PI, ideal sensor, true peak cable force | 153.4 ± 0.2 N | 3 | `e10_editor_tasks.json` → `A4c` |
| A4c PI, HX711 10 SPS | 217.4 ± 1.2 N (+64.0 ± 1.1 N paired) | 3 | same |
| A4c PI, HX711 80 SPS | +9.2 ± 0.2 N | 3 | same |
| A4c PI, NAU7802 320 SPS | +1.9 ± 0.5 N | 3 | same |
| A4c PI, ADS1220 1 kSPS / 2 kSPS, ADS131M04 4 kSPS | +0.0 ± 0.3 / ± 0.2 / ± 0.2 N | 3 | same |
| A4c PI gains | Kp = 0.5, Ki = 10 s⁻¹ (crossover ≈ 1.8 Hz, normalized loop) | – | `e10_editor_tasks.py` |
| A4d threshold (50 % of median peak extension rate) | 35.5 °/s (peak 71.1 °/s) | 42 kicks, seed 1 | `e10_editor_tasks.json` → `A4d` |
| A4d timing error, five IMUs of E3 | 0.028–0.069 ms RMS (≤ 0.003 % of kick) | 42 kicks | same |
| A4d timing error at 0.1 / 0.3 / 1 °/s/√Hz | 0.93 / 2.79 / 8.92 ms RMS | 42 kicks | same |
| A4d spurious crossings at 0.03 / 0.1 / 0.3 °/s/√Hz | 1 / 9 / 43 (the 1 is in the noise-free signal) | 42 kicks | same |
| A4e GaN saving at equal 20 kHz, all 27 cases | 2.11–5.68 % | 1 seed/drag | `e10_editor_tasks.json` → `A4e` |
| A4e GaN 40 kHz vs. Si 20 kHz saving | 5.41–8.92 % | 1 | same |
| A4e Si/GaN inverter loss ratio, 40 kHz | 2.42–5.02× | 1 | same |
| A4e main effects on equal-frequency saving: Qrr / drag / h | 3.52 / 0.04 / 0.003 pp | 1 | same |
| A4e main effects on Tj max (Si, 40 kHz): Qrr / h / drag | 3.22 / 2.19 / 0.07 K | 1 | same |
| B2 determinism, 3 E5 cases | max relative difference 0 (51 values) | – | `determinism_check.json` |

## 3. New figures

- `research/experiments/results/fig_e10_pi_force_loop.png`: Converter latency under a continuous PI force loop (E10). True peak cable force, mean ± 95 % CI over three seeds; target 160 N, design load 250 N. Evidence class: simulation.
- `research/experiments/results/fig_e10_fast_trigger.png`: Fast-event trigger (E10). RMS timing error of a 50 % gyroscope-rate threshold detector against gyroscope noise density; squares mark the five parts of E3. Seed 1, 42 kicks. Evidence class: simulation.

## 4. Proposed text changes (OLD → NEW)

**III-A, paragraph "Simulation D is a MuJoCo…"**
OLD: "With default coefficients, one knee alone dissipates about 36 W, so the load is about twice the largest value the balance allows."
NEW: "With default coefficients, one knee alone dissipates about 34 W (33.6 ± 3.7 W over three seeds), so the load is nearly twice the largest value the balance allows."

**III-C, paragraph "Each case runs for 120 s…", end**
OLD: "…and on two resolutions (9 and 11 bits) never used for fitting."
NEW: "…and on two resolutions (9 and 11 bits) never used for fitting. E10 adds a continuous PI force loop, a fast-event gyroscope detector, a 100 ns GaN dead time and a joint factorial over Q_{rr}, convection coefficient and drag."

**IV-A, first paragraph, end**
OLD: "GaN wins in every case, but by a system margin of roughly 4–7 %, not by the multiple its device figures suggest (S, D)."
NEW: "GaN wins in every case, but by a system margin of roughly 4–7 %, not by the multiple its device figures suggest (S, D). The battery sum omits two terms: the motor's braking power, 3.08 W on average, is dissipated rather than regenerated, and gearbox and clutch losses are not modeled. With the 100 ns dead time of one open GaN drive in place of 15 ns, the GaN inverter loss at 40 kHz rose from 0.54 W to 0.65 W and its saving against silicon at 20 kHz fell from 7.2 % to 6.7 % (3.9 % to 3.7 % at an equal 20 kHz). A full-factorial run over the silicon Q_{rr} (0, 122 and 244 nC), the convection coefficient (100, 500 and 1000 W/m²K) and the drag scaling (×0.12, ×0.44 and ×1.0) placed the equal-frequency saving between 2.1 % and 5.7 % and the 40 kHz saving between 5.4 % and 8.9 %. Q_{rr} accounted for nearly all of the spread, drag for at most 0.1 percentage point and the convection coefficient for none, and GaN lowered battery power in all 27 combinations (S)."

**IV-B, heading** (optional)
OLD: "B. Load-Cell Converter: Latency, Not Resolution, Under an Iterative Force Law (E2)"
NEW: "B. Load-Cell Converter: Latency, Not Resolution (E2, E10)"

**IV-B, new paragraph after "A cold-water zero shift of 3 N…"**
NEW: "To test whether the latency result depends on the iterative law, E10 replaced it with a continuous PI loop on cable force at 200 Hz, keeping the trigger and phase estimate and using the key-point force profile as the reference (*K*_{p} = 0.5, *K*_{i} = 10 s^{−1} on the normalized loop, a crossover near 1.8 Hz). With an ideal sensor the true peak force was 153.4 ± 0.2 N over three seeds. The HX711 at 10 SPS raised it by 64.0 ± 1.1 N to 217.4 ± 1.2 N, the HX711 at 80 SPS by 9.2 ± 0.2 N and the NAU7802 at 320 SPS by 1.9 ± 0.5 N; at 1 kSPS and faster the difference was 0.0 N within ±0.3 N (Fig. X). Converter latency therefore still orders the converters under continuous force control, but the size of the error depends on the control law: the slow converter overshoots less than under the iterative law, while the 80 and 320 SPS parts err more. The PI result holds for one gain setting (S)."

**IV-C, paragraph "*Challenge.* Sensor grade…", last sentence**
OLD: "It does not show that sensor grade is irrelevant for fast-event detection, for three-dimensional orientation or under vibration and temperature transients, none of which was modelled."
NEW: "E10 therefore tested a fast-event detector: a gyroscope-rate threshold at 50 % of the median peak knee extension rate (35.5 °/s), low-pass filtered at 20 Hz, on the knee rate logged over 42 kicks of seed 1. The five parts timed the event within 0.028–0.069 ms RMS, at most 0.003 % of the kick. The timing error grew in proportion to the noise density, reached 0.93 ms at 0.1 °/s/√Hz, where spurious threshold crossings began (9 in 42 kicks), and exceeded 5 ms between 0.3 and 1 °/s/√Hz (Fig. Y). Chip grade thus starts to matter for such a detector only at noise densities more than ten times that of the noisiest part tested. This is a detector-level analysis with white gyroscope noise only; three-dimensional orientation, vibration and temperature transients were not modeled (S)."

**VI. Limitations**
OLD: "The converter result is specific to the once-per-cycle iterative force law; a continuous force loop is treated only analytically, by Eq. (2)."
NEW: "A continuous force loop was simulated with one PI gain setting (E10); Eq. (2) covers other bandwidths analytically."

OLD: "the GaN dead time (15 ns from reference designs, whereas one open GaN drive uses 100 ns),"
NEW: "the GaN dead time (15 ns from reference designs; 100 ns, used by one open GaN drive, was rerun in E10),"

OLD: "the uncertain parameters were varied one at a time (Q_{rr} range, filter order, water load, E8), not in a joint sensitivity analysis."
NEW: "Q_{rr}, the convection coefficient and the drag were varied jointly in a 27-case factorial (E10), and the HX711 filter order and the encoder non-idealities one at a time (E8); no global sensitivity analysis covers the other experiments."

OLD: "and tests only a slow-event trigger."
NEW: "and tests one slow-event trigger in closed loop and one fast-event detector offline (E10)."

**Data and Code Availability**
OLD: "the experiment scripts (E1–E9)"
NEW: "the experiment scripts (E1–E10)"

## 5. Disagreements with the current paper

1. **III-A, "about 36 W".** Three seeds give 33.64 ± 3.72 W (added mass ×1) and 34.47 ± 3.80 W (×0.65). The 36 W came from one seed over a shorter window. Fix in Sec. 4.
   Command: `cd research/experiments && python e10_editor_tasks.py` (lines "A2" in `results/e10_log.txt`).
2. **IV-A and abstract, "battery power only about 4–7 %" and "2.4–4.8×".** These ranges come from varying Q_rr alone at the original load. The joint factorial gives a wider spread: equal-frequency saving 2.1–5.7 %, 40 kHz-vs-20 kHz saving 5.4–8.9 %, inverter ratio 2.42–5.02×. The conclusion (GaN always better, by a single-digit percentage) stands. If the ranges should cover the joint result, change "4–7 %" to "2–9 %" and "2.4–4.8×" to "2.4–5.0×" in the abstract, IV-A and the table row "GaN reduces inverter loss…".
   Command: same; lines "A4e" in `results/e10_log.txt`.
3. **M4's "~3 W unaccounted" is not a defect of the current text.** IV-A already lists the 3.00 W control-electronics term in the battery sum.

## 6. Commit and file list

The commit hash is given in the author's message (a commit cannot contain its own hash).
File list (`git ls-files`, 245 files):

```
.gitattributes
.gitignore
CITATION.cff
LICENSE
MuJoCo Simulation/README.md
MuJoCo Simulation/build_scene.py
MuJoCo Simulation/check_sim.bat
MuJoCo Simulation/check_sim.py
MuJoCo Simulation/exo_bench.xml
MuJoCo Simulation/exo_controller.py
MuJoCo Simulation/exo_diver.xml
MuJoCo Simulation/exo_params.py
MuJoCo Simulation/exo_sim.py
MuJoCo Simulation/labels.json
MuJoCo Simulation/make_parts.py
MuJoCo Simulation/meshes/bcd_jacket.stl
MuJoCo Simulation/meshes/cable_pulley.stl
MuJoCo Simulation/meshes/capsule_lid.stl
MuJoCo Simulation/meshes/capsule_shell.stl
MuJoCo Simulation/meshes/carrier_plate.stl
MuJoCo Simulation/meshes/cover_dish.stl
MuJoCo Simulation/meshes/cuff_strap.stl
MuJoCo Simulation/meshes/driving_disc.stl
MuJoCo Simulation/meshes/fin_blade.stl
MuJoCo Simulation/meshes/fin_pocket.stl
MuJoCo Simulation/meshes/hinge_bracket.stl
MuJoCo Simulation/meshes/planet_gear.stl
MuJoCo Simulation/meshes/ring_gear.stl
MuJoCo Simulation/meshes/shank_cuff.stl
MuJoCo Simulation/meshes/shank_flesh.stl
MuJoCo Simulation/meshes/shank_strap.stl
MuJoCo Simulation/meshes/sun_gear.stl
MuJoCo Simulation/meshes/thigh_cuff.stl
MuJoCo Simulation/meshes/thigh_flesh.stl
MuJoCo Simulation/meshes/thigh_strap.stl
MuJoCo Simulation/meshes/torsion_spring.stl
MuJoCo Simulation/meshes/torso_flesh.stl
MuJoCo Simulation/meshes/waist_belt.stl
MuJoCo Simulation/model_data.json
MuJoCo Simulation/requirements.txt
MuJoCo Simulation/results_mujoco/REPORT_mujoco.md
MuJoCo Simulation/results_mujoco/demo_actuator_exploded.mp4
MuJoCo Simulation/results_mujoco/demo_knee.mp4
MuJoCo Simulation/results_mujoco/demo_overview.mp4
MuJoCo Simulation/results_mujoco/mujoco_results.png
MuJoCo Simulation/results_mujoco/results_mujoco.json
MuJoCo Simulation/run_bench.bat
MuJoCo Simulation/run_bench.py
MuJoCo Simulation/run_sim.bat
MuJoCo Simulation/run_sim.py
MuJoCo Simulation/setup_env.bat
README.md
RESEARCH_SUMMARY.md
knee_exo_sim.py
knee_lab.html
model_data.json
opensim_knee/README.md
opensim_knee/build_model.py
opensim_knee/knee_exosuit.osim
opensim_knee/knee_no_exo.osim
opensim_knee/results_opensim/REPORT_opensim.md
opensim_knee/results_opensim/model_adv_10.osim
opensim_knee/results_opensim/model_adv_15.osim
opensim_knee/results_opensim/model_adv_5.osim
opensim_knee/results_opensim/model_assist_off.osim
opensim_knee/results_opensim/model_assist_on.osim
opensim_knee/results_opensim/model_no_exo.osim
opensim_knee/results_opensim/model_sweep_0.osim
opensim_knee/results_opensim/model_sweep_240.osim
opensim_knee/results_opensim/model_sweep_320.osim
opensim_knee/results_opensim/model_sweep_80.osim
opensim_knee/results_opensim/opensim_results.json
opensim_knee/results_opensim/opensim_results.png
opensim_knee/results_opensim/ref_assist_off.sto
opensim_knee/results_opensim/ref_assist_on.sto
opensim_knee/results_opensim/ref_no_exo.sto
opensim_knee/results_opensim/solution_adv_10.sto
opensim_knee/results_opensim/solution_adv_15.sto
opensim_knee/results_opensim/solution_adv_5.sto
opensim_knee/results_opensim/solution_assist_off.sto
opensim_knee/results_opensim/solution_assist_on.sto
opensim_knee/results_opensim/solution_no_exo.sto
opensim_knee/results_opensim/solution_sweep_0.sto
opensim_knee/results_opensim/solution_sweep_240.sto
opensim_knee/results_opensim/solution_sweep_320.sto
opensim_knee/results_opensim/solution_sweep_80.sto
opensim_knee/run_moco.py
opensim_knee/run_opensim.bat
opensim_knee/view_simulation.bat
opensim_knee/view_simulation.py
reproduce.sh
requirements.txt
research/README.md
research/experiments/REPORT_experiments.md
research/experiments/check_determinism.py
research/experiments/e10_editor_tasks.py
research/experiments/e1_power_stage.py
research/experiments/e2_loadcell_adc.py
research/experiments/e3_imu_trigger.py
research/experiments/e4_encoder.py
research/experiments/e5_robustness.py
research/experiments/e6_reduced_models.py
research/experiments/e7_other_exosuits.py
research/experiments/e8_audit_reruns.py
research/experiments/e9_revisions.py
research/experiments/exp_common.py
research/experiments/fig_e10.py
research/experiments/make_figures.py
research/experiments/results/SHA256SUMS
research/experiments/results/determinism_check.json
research/experiments/results/e10_editor_tasks.json
research/experiments/results/e10_log.txt
research/experiments/results/e1_mission.npz
research/experiments/results/e1_power.json
research/experiments/results/e2_adc.json
research/experiments/results/e2_log.txt
research/experiments/results/e3_imu.json
research/experiments/results/e3_log.txt
research/experiments/results/e4_encoder.json
research/experiments/results/e4_log.txt
research/experiments/results/e5_log.txt
research/experiments/results/e5_robustness.json
research/experiments/results/e6_log.txt
research/experiments/results/e6_reduced.json
research/experiments/results/e7_classes.json
research/experiments/results/e8_audit.json
research/experiments/results/e9_log.txt
research/experiments/results/e9_revisions.json
research/experiments/results/fig_e10_fast_trigger.png
research/experiments/results/fig_e10_pi_force_loop.png
research/experiments/results/fig_e1_power_stage.png
research/experiments/results/fig_e2_loadcell_adc.png
research/experiments/results/fig_e3_imu_trigger.png
research/experiments/results/fig_e4_encoder.png
research/experiments/run_experiments.bat
research/paper/EDITOR_HANDOFF.md
research/paper/REVIEW_manuscript.md
research/paper/build/build_paper.js
research/paper/build/package-lock.json
research/paper/build/package.json
research/paper/figures/data/traces.npz
research/paper/figures/fig01_system.pdf
research/paper/figures/fig01_system.png
research/paper/figures/fig01_system.svg
research/paper/figures/fig02_power_stage.pdf
research/paper/figures/fig02_power_stage.png
research/paper/figures/fig02_power_stage.svg
research/paper/figures/fig03_loadcell_adc.pdf
research/paper/figures/fig03_loadcell_adc.png
research/paper/figures/fig03_loadcell_adc.svg
research/paper/figures/fig04_adc_map.pdf
research/paper/figures/fig04_adc_map.png
research/paper/figures/fig04_adc_map.svg
research/paper/figures/fig05_imu.pdf
research/paper/figures/fig05_imu.png
research/paper/figures/fig05_imu.svg
research/paper/figures/fig06_encoder.pdf
research/paper/figures/fig06_encoder.png
research/paper/figures/fig06_encoder.svg
research/paper/figures/fig07_water_load.pdf
research/paper/figures/fig07_water_load.png
research/paper/figures/fig07_water_load.svg
research/paper/figures/fig08_other_classes.pdf
research/paper/figures/fig08_other_classes.png
research/paper/figures/fig08_other_classes.svg
research/paper/figures/fig_data.py
research/paper/figures/make_fig01.py
research/paper/figures/make_paper_figures.py
research/paper/manuscript.docx
research/paper/manuscript.pdf
research/paper/render_scripts/cases.py
research/paper/render_scripts/make_offscreen.py
research/paper/render_scripts/make_viewer_shots.py
research/paper/render_scripts/wincap.py
research/paper/renders/MANIFEST.md
research/paper/renders/e1_power_stage_key_assist_peak.png
research/paper/renders/e1_power_stage_key_return_stroke.png
research/paper/renders/e1_power_stage_range_pm50ms.png
research/paper/renders/e2_ads1220_1000sps_key.png
research/paper/renders/e2_ads1220_1000sps_range.png
research/paper/renders/e2_compare_4adc_same_instant.png
research/paper/renders/e2_hx711_10sps_key.png
research/paper/renders/e2_hx711_10sps_range.png
research/paper/renders/e2_hx711_80sps_key.png
research/paper/renders/e2_hx711_80sps_range.png
research/paper/renders/e2_ideal_key.png
research/paper/renders/e2_ideal_range.png
research/paper/renders/e3_icm42688p_key.png
research/paper/renders/e3_icm42688p_range.png
research/paper/renders/e3_icm42688p_softtissue_key.png
research/paper/renders/e3_icm42688p_softtissue_range.png
research/paper/renders/e3_trigger_events_6kicks.png
research/paper/renders/e4_enc24_key.png
research/paper/renders/e4_enc8_key.png
research/paper/renders/e4_range_pm40ms_24bit_vs_8bit.png
research/paper/renders/live.json
research/paper/renders/live_e1_power_stage_assist_peak.png
research/paper/renders/live_e1_power_stage_return_stroke.png
research/paper/renders/live_e2_ads1220_1000sps.png
research/paper/renders/live_e2_hx711_10sps.png
research/paper/renders/live_e2_hx711_80sps.png
research/paper/renders/live_e2_ideal.png
research/paper/renders/live_e3_icm42688p.png
research/paper/renders/live_e3_icm42688p_softtissue.png
research/paper/renders/live_e4_enc24.png
research/paper/renders/live_e4_enc8.png
research/paper/renders/live_simD_baseline.png
research/paper/renders/live_water_m0_full.png
research/paper/renders/live_water_m0_low.png
research/paper/renders/live_water_m2_full.png
research/paper/renders/live_water_m2_low.png
research/paper/renders/plan.json
research/paper/renders/simD_baseline_key.png
research/paper/renders/simD_baseline_range.png
research/paper/renders/water_compare_2x2_same_instant.png
research/paper/renders/water_m0_full_key.png
research/paper/renders/water_m0_full_range.png
research/paper/renders/water_m0_low_key.png
research/paper/renders/water_m0_low_range.png
research/paper/renders/water_m2_full_key.png
research/paper/renders/water_m2_full_range.png
research/paper/renders/water_m2_low_key.png
research/paper/renders/water_m2_low_range.png
research/paper/validation/chip_practice.md
research/paper/validation/datasheet_audit.md
research/paper/validation/device_classes.json
research/paper/validation/device_classes.md
research/paper/validation/source_validation.md
research/paper_plan.md
research/reports/Underwater knee exoskeleton landscape.md
research/research_notes/Underwater knee exoskeleton landscape/electronics_semiconductors.md
research/research_notes/Underwater knee exoskeleton landscape/hackathons_opensource_patents.md
research/research_notes/Underwater knee exoskeleton landscape/market_land_exoskeletons.md
research/research_notes/Underwater knee exoskeleton landscape/market_underwater_diving.md
research/research_notes/Underwater knee exoskeleton landscape/models_datasets_tools.md
research/research_notes/Underwater knee exoskeleton landscape/papers_knee_exo_control.md
research/research_notes/Underwater knee exoskeleton landscape/papers_underwater_swimming.md
results/REPORT.md
results/fig1_validation.png
results/fig2_controller.png
results/fig3_iteration_and_motor.png
results/fig4_thresholds.png
results/fig5_trigger_robustness.png
results/knee_module.gif
results/results.json
```
