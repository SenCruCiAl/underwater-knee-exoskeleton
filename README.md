# Underwater Knee Exoskeleton: Closed-Loop Simulation of Semiconductor Specifications

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)
![MuJoCo 3.14.0](https://img.shields.io/badge/MuJoCo-3.14.0-orange.svg)

Code, data and manuscript for **"Which Semiconductor Specifications Govern Exoskeleton Performance?"**, a
simulation study of a cable-driven underwater knee exoskeleton. The device model is rebuilt from published
parameters of Wu *et al.*, "An Underwater Exoskeleton for Scuba Diving: Reducing Air Consumption and Muscle
Activation," *IEEE Trans. Robot.*, vol. 41, 2025, doi:[10.1109/TRO.2025.3621405](https://doi.org/10.1109/TRO.2025.3621405).

Datasheet-based models of power transistors, load-cell converters, inertial sensors and encoders are placed inside
the exoskeleton's closed control loop in MuJoCo, to test whether component figures of merit predict system-level
performance.

> **Scope.** All results are simulation predictions. No hardware was built or tested in this study.

---

## Key findings

| Component | Figure-of-merit expectation | Closed-loop result (simulation) |
|---|---|---|
| Power stage (Si vs. GaN) | GaN multiplies efficiency | Inverter loss falls 2.4–4.8×, but battery power only 4–7 % |
| Load-cell converter | More bits, better force control | Latency decides: a 10 SPS converter overshoots to ~266–268 N (target 160 N); ≥ 320 SPS stays within 0.4 N |
| Inertial sensor | Lower noise, better angle | Five chips give the same knee-angle error; the fusion filter and mounting set it |
| Encoder | More counts, smoother torque | No measurable gain above 12 bits; noise and read latency matter more |

The conclusions hold across ten random seeds and a water load calibrated to a published fin-swimming power
balance (experiment E9).

## Repository layout

| Path | Contents |
|---|---|
| [`research/paper/`](research/paper) | Manuscript (`manuscript.pdf`, `.docx`), its build script, figures, renders and the source and datasheet audits |
| [`research/experiments/`](research/experiments) | Experiments E1–E10, the determinism check, stored results (`results/`) and the write-up [`REPORT_experiments.md`](research/experiments/REPORT_experiments.md) |
| [`MuJoCo Simulation/`](MuJoCo%20Simulation) | Simulation D: the MuJoCo model of the diver and exoskeleton used by all experiments |
| [`opensim_knee/`](opensim_knee) | Simulation C: OpenSim 4.5 / Moco musculoskeletal knee model |
| `knee_exo_sim.py`, `knee_lab.html`, [`results/`](results) | Simulations A–B: Python twin and interactive browser lab |
| [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md) | Summary of simulations A–D |
| [`research/README.md`](research/README.md) | Guide to the research folder (landscape report, notes, audits) |

## Experiments

| ID | Question | Script | Output |
|---|---|---|---|
| E1 | Si vs. GaN inverter losses, battery power, junction temperature | `e1_power_stage.py` | `e1_power.json` |
| E2 | Load-cell converter rate, settling and noise vs. the force law | `e2_loadcell_adc.py` | `e2_adc.json` |
| E3 | IMU grade, fusion time constant and mounting vs. the knee trigger | `e3_imu_trigger.py` | `e3_imu.json` |
| E4 | Encoder resolution vs. torque chatter and energy | `e4_encoder.py` | `e4_encoder.json` |
| E5 | Robustness: 5 seeds, 6 water-load scalings | `e5_robustness.py` | `e5_robustness.json` |
| E6 | Reduced-order laws checked against the closed loop | `e6_reduced_models.py` | `e6_reduced.json` |
| E7 | Transfer to five other exoskeleton classes | `e7_other_exosuits.py` | `e7_classes.json` |
| E8 | Datasheet-audit reruns (HX711 filter order, encoder noise and delay) | `e8_audit_reruns.py` | `e8_audit.json` |
| E9 | Water load calibrated to the power balance, 10 seeds, Eq. (3) out of sample | `e9_revisions.py` | `e9_revisions.json` |
| E10 | Reviewer checks: power flow, GaN dead time, PI force loop, fast IMU trigger, joint sensitivity | `e10_editor_tasks.py` | `e10_editor_tasks.json` |

All outputs are in `research/experiments/results/`, with SHA-256 checksums in `results/SHA256SUMS`.

## Reproducing the results

### 1. Environment

Python 3.11 with the exact versions in [`requirements.txt`](requirements.txt) (MuJoCo 3.14.0, NumPy 2.4.6,
SciPy 1.17.1, Matplotlib 3.11.2).

```bash
conda create -n mujoco -c conda-forge python=3.11
conda activate mujoco
pip install -r requirements.txt
```

On Windows, `MuJoCo Simulation\setup_env.bat` creates the same environment.

### 2. Smoke test (about 1 minute)

Verifies the stored results against their checksums, reruns E1 and reruns three stored cases.

```bash
./reproduce.sh                                   # Linux / macOS
research\experiments\run_experiments.bat smoke   # Windows
```

Expected output (abridged):

```
Si: Infineon BSC035N10NS5 (100 V OptiMOS 5)  20 kHz  inverter  1.12 W avg ...  battery  19.0 W
GaN: EPC2218 (100 V eGaN)                    40 kHz  inverter  0.54 W avg ...  battery  17.7 W
51 values from 3 cases; max relative difference 0
Smoke test passed.
```

### 3. Full run

```bash
./reproduce.sh full                              # Linux / macOS
research\experiments\run_experiments.bat         # Windows
```

This runs E1–E10, the figures and the determinism check, and takes several hours. Set the worker count with
`E5_WORKERS` (default 4); each worker needs about 1.5 GB of memory. A 120 s simulation takes about 16 s on one core.

Headline numbers a full run should reproduce:

| Quantity | Value | File |
|---|---|---|
| Battery power, Si BSC035N10NS5 @ 20 kHz | 19.04 W | `e1_power.json` |
| Battery power, GaN EPC2218 @ 40 kHz | 17.66 W | `e1_power.json` |
| Peak phase current | 30.02 A | `e1_power.json` |
| True peak cable force, HX711 @ 10 SPS (5 seeds) | 268.3 ± 7.1 N | `e5_robustness.json` |
| Same, calibrated nominal water load (10 seeds) | 266.06 ± 6.09 N | `e9_revisions.json` |
| Calibrated drag scaling, 19 W per knee | ×0.442 | `e9_revisions.json` |
| Eq. (3) out-of-sample mean absolute error, 8–12 bits | 10.0 % | `e9_revisions.json` |

Intervals are 95 % confidence intervals from the *t* distribution over seeds. The simulations are deterministic for
a given seed: `check_determinism.py` reruns stored cases and requires a match to a relative 1e-9.

### 4. Paper

```bash
cd research/paper/build && npm ci && node build_paper.js   # writes research/paper/manuscript.docx
```

## Citation

If you use this code or its results, please cite it using [`CITATION.cff`](CITATION.cff) (GitHub: *Cite this
repository*).

## License

[MIT](LICENSE) © 2026 Sidhant Sinha. The exoskeleton design being modeled is that of Wu *et al.* (2025); datasheet
values belong to their manufacturers and are cited in the paper.
