# OpenSim knee-exosuit simulation

A musculoskeletal (OpenSim 4.5 + Moco) model of the knee-extension module from Wu et al., IEEE T-RO 2025.

## Run
Double-click `run_opensim.bat`, or run from a terminal:

```
run_opensim.bat          full study (~3 min): 3 conditions + force sweep + onset-timing sweep
run_opensim.bat --quick  3 conditions only
```

The OpenSim Python environment is at `%USERPROFILE%\miniconda3\envs\opensim`. The .bat file sets the PATH that the IPOPT solver needs.

## Files
| File | What it is |
|---|---|
| `build_model.py` | Builds `knee_exosuit.osim` and `knee_no_exo.osim` (thigh, knee pin joint, shank + foot + fin, water added mass + drag, 9 knee muscles, exo Bowden cable over a 99 mm wrap cylinder) |
| `run_moco.py` | Moco tracking of the paper's knee motion with minimum muscle effort. Prescribes the exo cable force, compares with Table II and runs the threshold sweeps |
| `results_opensim/REPORT_opensim.md` | Results tables |
| `results_opensim/opensim_results.png` | Figures |
| `results_opensim/opensim_results.json` | All numbers |
| `results_opensim/model_*.osim`, `solution_*.sto` | Per-case model and solution. Load both in the OpenSim GUI to animate |

## Viewing in the OpenSim GUI
Install the free OpenSim 4.5 desktop app from simtk.org. Then use **File > Open Model** on `results_opensim/model_assist_on.osim` and **File > Load Motion** on `solution_assist_on.sto`. Press play.

## Main assumptions
- Thigh fixed and ankle fixed, so this is a knee-only module.
- Hydrodynamics are relative-rotation drag plus added mass.
- Muscle strengths come from Rajagopal 2016, with rigid tendons and tendon slack lengths recalculated for this geometry.
- The exo force is prescribed from paper Fig. 10b, with no controller in the loop. The controller is simulated in `../knee_exo_sim.py` and `../knee_lab.html`.
