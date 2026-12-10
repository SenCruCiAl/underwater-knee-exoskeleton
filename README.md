# Underwater knee exoskeleton: simulations and paper

Simulation-only study of a cable-driven underwater knee exoskeleton, rebuilt from Wu X. et al., *An Underwater
Exoskeleton for Scuba Diving*, IEEE T-RO 41 (2025), doi:10.1109/TRO.2025.3621405, and a paper on which semiconductor
specifications govern its closed-loop performance.

| Folder / file | What it is |
|---|---|
| `research/paper/manuscript.pdf`, `.docx` | The paper. Built by `research/paper/build/build_paper.js` (Node, `docx`). |
| `research/experiments/` | Experiments E1–E9 on the MuJoCo model; `run_experiments.bat` reruns all of them. Results in `results/`. |
| `MuJoCo Simulation/` | Simulation D: the MuJoCo model of the diver and exoskeleton (`run_sim.bat`). |
| `opensim_knee/` | Simulation C: OpenSim / Moco knee model. |
| `knee_exo_sim.py`, `knee_lab.html`, `results/` | Simulations A–B: Python twin and browser lab. |
| `RESEARCH_SUMMARY.md` | Summary of simulations A–D. |
| `research/README.md` | Guide to the research folder (landscape report, notes, validation audits). |

## Running

Conda env with the packages in `MuJoCo Simulation/requirements.txt` (MuJoCo 3.x, NumPy, SciPy, Matplotlib), then:

```
cd research/experiments
run_experiments.bat
```

All results are simulation predictions; no hardware was tested.
