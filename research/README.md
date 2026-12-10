# Research folder: underwater knee exoskeleton

Background research and software experiments for a paper built on this project's rebuild of Wu X. et al., *An Underwater Exoskeleton for Scuba Diving*, IEEE T-RO 41 (2025), doi:10.1109/TRO.2025.3621405. The paper itself, its four simulations (A–D) and their results are summarised in [`../RESEARCH_SUMMARY.md`](../RESEARCH_SUMMARY.md). This folder adds what that file does not cover:
- what else exists in the market and the literature as of December 2026;
- four semiconductor experiments run on Simulation D.

Hardware is a separate study.

## Start here

| Read | What it is |
|---|---|
| [`reports/Underwater knee exoskeleton landscape.md`](reports/Underwater%20knee%20exoskeleton%20landscape.md) | **Main report.** Market, papers, models and datasets, open source and patents, electronics: comparison tables and a summary, with every claim cited. |
| [`experiments/REPORT_experiments.md`](experiments/REPORT_experiments.md) | **Experiments E1–E7:** inverter Si vs GaN, load-cell ADC, MEMS IMU, encoder bits, each in closed loop on Simulation D. Results, figures and what they change in the hardware plan. |
| [`paper/manuscript.docx`](paper/manuscript.docx) | **Paper draft** (IEEE style): built by `paper/build/build_paper.js`; figures in `paper/figures/`, render evidence in `paper/renders/`, source and datasheet audits in `paper/validation/`. |
| [`paper_plan.md`](paper_plan.md) | Paper outline: each claim mapped to its evidence file, plus the gaps to close before writing. |

## Research notes (raw, cited)

`research_notes/Underwater knee exoskeleton landscape/` holds one file per research thread. Each claim carries its source link, and manufacturer claims are marked as such.

| File | Covers |
|---|---|
| `market_land_exoskeletons.md` | Knee and lower-limb exoskeletons on sale or announced 2023–2026 (medical, industrial, consumer), prices, companies, market-size estimates |
| `market_underwater_diving.md` | Diver propulsion (DPVs, wearable thrusters, powered fins), diving market, air consumption, battery transport rules |
| `papers_underwater_swimming.md` | Underwater and swimming exoskeletons (DiveMate, PEAKED and others), fin-swimming biomechanics, energetics and hydrodynamics |
| `papers_knee_exo_control.md` | Land knee exoskeleton outcomes 2022–2026, learning-based and simulation-trained controllers |
| `models_datasets_tools.md` | Simulators (MuJoCo, OpenSim, Isaac and others), musculoskeletal models, datasets, learned models |
| `hackathons_opensource_patents.md` | Maker and student projects, open-source exoskeleton and motor-drive projects, competitions, patents |
| `electronics_semiconductors.md` | Datasheet values for the inverter FETs, gate drivers, ADCs, IMUs, encoders, MCU and cells (the inputs to E1–E4) |

## Experiments (`experiments/`)

| File | Purpose |
|---|---|
| `exp_common.py` | Harness: subclasses Simulation D's `ExoSim` and swaps in models of real sensor chips; no change to `MuJoCo Simulation/` |
| `e1_power_stage.py` | E1: inverter losses, battery life and junction temperature for 2 Si MOSFETs vs 2 GaN FETs, 20–200 kHz |
| `e2_loadcell_adc.py` | E2: load-cell ADC rate, settling and noise vs the force iteration |
| `e3_imu_trigger.py` | E3: MEMS IMU grade, fusion time constant and mounting error vs the knee-angle trigger |
| `e4_encoder.py` | E4: encoder resolution vs motor-loop chatter and energy |
| `e5_robustness.py` | E5: E2–E4 key cases over 5 seeds, plus 6 drag/added-mass scalings (95% CI) |
| `e6_reduced_models.py` | E6: reduced-order ADC, loop-delay and encoder laws checked against the closed loop |
| `e7_other_exosuits.py` | E7: the E6 laws and the E1 loss model applied to five other exosuit classes |
| `make_figures.py` | The four result figures |
| `run_experiments.bat` | Double-click to rerun everything (about 12 min, `mujoco` conda env) |
| `results/` | `e1_power.json`, `e2_adc.json`, `e3_imu.json`, `e4_encoder.json`, `e1_mission.npz`, logs, `fig_e1`–`fig_e4` PNGs |

## Not in this folder

- **Third-party papers and datasheets (PDFs)** were read online and cited by link, not downloaded.
- **Air consumption** is still not modelled by any simulation.
