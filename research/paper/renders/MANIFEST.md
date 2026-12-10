# Evidence images: Simulation D and experiments E1-E4

Proof images that each simulation case ran, made by `research/paper/render_scripts/`. Every image comes
from a full 120 s `exp_common.run(seed=1, ...)` of Simulation D (MuJoCo), with the case objects imported
from the experiment scripts. Each case renders the same steady-state kick: right-leg kick #44, the first to start after 100 s.
Same seed means the same kick sequence, so frames at the same sim time are paired across cases.

Reproduce from the project root:

- offscreen renders: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" [file prefix]`
- live viewer captures (run after the offscreen script): `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" [file prefix]`

## Notes

- **Single kick vs JSON means.** The results JSON and run summaries average the last 20 kicks, and each kick's
  peak is taken from its 1 %-phase-bin-averaged curve. The images show instantaneous values (0.5 ms physics
  step) of one kick, so peaks are higher than the binned means, and kick-to-kick variation (cable-force SD
  about 29 N) adds more. Where an overlay differs from the JSON by more than 3 %, the "Check" line says so.
- **E4** results JSON come from 60 s runs with chatter measured over 40-60 s. The renders use a kick at
  102-105 s of a 120 s run (identical up to 60 s); the Check line recomputes e4's own 40-60 s metric from that run.
- **E3** trigger spread in the JSON is the SD over about 49 kicks; the trigger sheet shows 6 kicks.
- **Water-load runs** have no results JSON; the Check line quotes each run's own 20-kick summary.
- **One run serves four cases.** `run(log=True)` is Sim D's default run. It is used for the Sim D baseline, E1,
  E2 "ideal" and water (1, 1) with assist on. `log=True` only records, so this run is identical to `run()` and
  `run(adc=None)` used by e2/e3.
- **Live captures** re-run the same `exp_common.run()` call with the viewer attached. The Check line confirms
  that the paused state is bit-identical to the recorded offscreen frame and that the run summary matches.

## Offscreen renders (mujoco.Renderer)

### simD_baseline_key.png
- Case: Sim D baseline (assist on, ideal sensors)
- Type: offscreen key frame, 1600x900, camera `knee_closeup_R`
- Run: `run(log=True)`
- Sim time / kick: 102.6945 s, kick #44 at 18.9 % (KEY: peak cable force of this kick)
- Values shown: true cable force 171.2 N; exo knee torque 17.0 N*m (0.212 N*m/kg); knee angle 42.8 deg; motor torque 8.2 N*m; controller cycle p 30.0 %
- Check: kick #44 peak cable force (N) vs run summary cable_peak: 171.21 here vs 154.23 reference (+11.0 %) -- single kick vs the 20-kick mean of per-kick, 1 %-phase-bin-averaged peaks (binning lowers peaks; kick-to-kick SD is about 29 N)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" simD_baseline_key`

### simD_baseline_range.png
- Case: Sim D baseline (assist on, ideal sensors)
- Type: offscreen range sheet, 6 tiles of 800x450, camera `knee_closeup_R`
- Run(s): `run(log=True)`
- Range: Sim D baseline | kick #44 (102.246-104.624 s), 0-40 % of the kick | frame with border = peak cable force | frames at 0.0-40.0 % of the kick
- Values shown, per tile:
  - Sim D defaults (assist on, ideal sensors), 102.2460 s, kick #44 0.0 %: true cable force 13.9 N; exo knee torque 1.4 N*m (0.017 N*m/kg); knee angle 61.3 deg; motor torque 0.9 N*m; controller cycle p 10.9 %
  - Sim D defaults (assist on, ideal sensors), 102.4360 s, kick #44 8.0 %: true cable force 94.1 N; exo knee torque 9.3 N*m (0.116 N*m/kg); knee angle 55.5 deg; motor torque 5.5 N*m; controller cycle p 19.1 %
  - Sim D defaults (assist on, ideal sensors), 102.6945 s, kick #44 18.9 % [KEY: peak cable force of this kick]: true cable force 171.2 N; exo knee torque 17.0 N*m (0.212 N*m/kg); knee angle 42.8 deg; motor torque 8.2 N*m; controller cycle p 30.0 %
  - Sim D defaults (assist on, ideal sensors), 102.8165 s, kick #44 24.0 %: true cable force 118.4 N; exo knee torque 11.7 N*m (0.146 N*m/kg); knee angle 35.2 deg; motor torque 6.2 N*m; controller cycle p 35.3 %
  - Sim D defaults (assist on, ideal sensors), 103.0065 s, kick #44 32.0 %: true cable force 34.2 N; exo knee torque 3.4 N*m (0.042 N*m/kg); knee angle 23.1 deg; motor torque 1.6 N*m; controller cycle p 43.5 %
  - Sim D defaults (assist on, ideal sensors), 103.1970 s, kick #44 40.0 %: true cable force 14.1 N; exo knee torque 1.4 N*m (0.017 N*m/kg); knee angle 15.3 deg; motor torque 0.4 N*m; controller cycle p 51.6 %
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" simD_baseline_range`

### e1_power_stage_key_return_stroke.png
- Case: E1 power stage
- Type: offscreen key frame, 1600x900, camera `actuators`
- Run: `run(log=True)`
- Sim time / kick: 103.3955 s, kick #44 at 48.3 % (KEY: max |motor torque| of the kick = peak phase current)
- Values shown: motor torque (output) +16.00 N*m   (limit 16); motor speed (output) -16.34 rad/s  (rotor  -936 rpm); phase current |tau|/(6*Kt) 30.0 A; peak |tau| within +-2.5 ms 16.00 N*m  (30.0 A, one 5 ms command step); cable force 7.9 N; controller cycle p 60.2 %  (return stroke, p 55-60 %)
- Check: phase current (A) vs e1_power.json i_peak: 30.02 here vs 30.02 reference (+0.0 %); |tau| at the 16 N*m limit for 3 physics steps (1.5 ms) in this kick, at p = 60.2 %
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e1_power_stage_key_return_stroke`

### e1_power_stage_key_assist_peak.png
- Case: E1 power stage
- Type: offscreen key frame, 1600x900, camera `actuators`
- Run: `run(log=True)`
- Sim time / kick: 102.6905 s, kick #44 at 18.7 % (KEY: assist peak (max |motor torque|, p 10-55 %))
- Values shown: motor torque (output) +10.08 N*m   (limit 16); motor speed (output) +2.57 rad/s  (rotor  +147 rpm); phase current |tau|/(6*Kt) 18.9 A; peak |tau| within +-2.5 ms 10.08 N*m  (18.9 A, one 5 ms command step); cable force 170.3 N; controller cycle p 30.0 %  (assist, p 10-55 %)
- Check: assist peak 18.9 A; REPORT_experiments.md: assist draws 13-19 A
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e1_power_stage_key_assist_peak`

### e1_power_stage_range_pm50ms.png
- Case: E1 power stage
- Type: offscreen range sheet, 6 tiles of 800x450, camera `actuators`
- Run(s): `run(log=True)`
- Range: E1 power stage (Sim D, assist on) | kick #44 (102.246-104.624 s) | -50, -27.5, -12.5, 0, +12.5, +50 ms around the max |motor torque| (end of the return-stroke rewind, p = 60.2 %)
- Values shown, per tile:
  - Sim D defaults (assist on, ideal sensors), 103.3455 s, kick #44 46.2 %: motor torque (output) -10.83 N*m   (limit 16); motor speed (output) -22.28 rad/s  (rotor -1277 rpm); phase current |tau|/(6*Kt) 20.3 A; peak |tau| within +-2.5 ms 10.83 N*m  (20.3 A, one 5 ms command step); cable force 8.0 N; controller cycle p 58.0 %  (return stroke, p 55-60 %)
  - Sim D defaults (assist on, ideal sensors), 103.3680 s, kick #44 47.2 %: motor torque (output) +2.32 N*m   (limit 16); motor speed (output) -24.44 rad/s  (rotor -1400 rpm); phase current |tau|/(6*Kt) 4.4 A; peak |tau| within +-2.5 ms 10.83 N*m  (20.3 A, one 5 ms command step); cable force 7.9 N; controller cycle p 58.9 %  (return stroke, p 55-60 %)
  - Sim D defaults (assist on, ideal sensors), 103.3830 s, kick #44 47.8 %: motor torque (output) +2.32 N*m   (limit 16); motor speed (output) -24.44 rad/s  (rotor -1400 rpm); phase current |tau|/(6*Kt) 4.4 A; peak |tau| within +-2.5 ms 10.83 N*m  (20.3 A, one 5 ms command step); cable force 7.9 N; controller cycle p 59.5 %  (return stroke, p 55-60 %)
  - Sim D defaults (assist on, ideal sensors), 103.3955 s, kick #44 48.3 % [KEY: max |motor torque|]: motor torque (output) +16.00 N*m   (limit 16); motor speed (output) -16.34 rad/s  (rotor  -936 rpm); phase current |tau|/(6*Kt) 30.0 A; peak |tau| within +-2.5 ms 16.00 N*m  (30.0 A, one 5 ms command step); cable force 7.9 N; controller cycle p 60.2 %  (return stroke, p 55-60 %)
  - Sim D defaults (assist on, ideal sensors), 103.4080 s, kick #44 48.9 %: motor torque (output) -2.21 N*m   (limit 16); motor speed (output) +4.34 rad/s  (rotor  +249 rpm); phase current |tau|/(6*Kt) 4.2 A; peak |tau| within +-2.5 ms 2.27 N*m  ( 4.3 A, one 5 ms command step); cable force 8.2 N; controller cycle p 60.6 %  (return stroke, p 55-60 %)
  - Sim D defaults (assist on, ideal sensors), 103.4455 s, kick #44 50.5 %: motor torque (output) -0.00 N*m   (limit 16); motor speed (output) +0.00 rad/s  (rotor    +0 rpm); phase current |tau|/(6*Kt) 0.0 A; peak |tau| within +-2.5 ms 0.00 N*m  ( 0.0 A, one 5 ms command step); cable force 8.2 N; controller cycle p 62.3 %  (slack)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e1_power_stage_range_pm50ms`

### e2_ideal_key.png
- Case: E2 load-cell ADC: Ideal
- Type: offscreen key frame, 1600x900, camera `knee_closeup_R`
- Run: `run(log=True)`
- Sim time / kick: 102.6945 s, kick #44 at 18.9 % (KEY: true peak cable force of this kick)
- Values shown: TRUE cable force 171.2 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 17.0 N*m
- Check: kick #44 true peak (N) vs e2_adc.json cable_peak (SD 29.1 N): 171.21 here vs 154.23 reference (+11.0 %) -- single kick vs the 20-kick mean of per-kick, 1 %-phase-bin-averaged peaks (binning lowers peaks; kick-to-kick SD is about 29 N)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_ideal_key`

### e2_ideal_range.png
- Case: E2 load-cell ADC: Ideal
- Type: offscreen range sheet, 6 tiles of 800x450, camera `knee_closeup_R`
- Run(s): `run(log=True)`
- Range: E2 load-cell ADC: Ideal | kick #44 (102.246-104.624 s), 0-35 % of the kick | border = true peak cable force | frames at 0.0-35.0 % of the kick
- Values shown, per tile:
  - Sim D defaults (assist on, ideal sensors), 102.2460 s, kick #44 0.0 %: TRUE cable force 13.9 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 1.4 N*m
  - Sim D defaults (assist on, ideal sensors), 102.4120 s, kick #44 7.0 %: TRUE cable force 84.1 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 8.3 N*m
  - Sim D defaults (assist on, ideal sensors), 102.5785 s, kick #44 14.0 %: TRUE cable force 146.4 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 14.5 N*m
  - Sim D defaults (assist on, ideal sensors), 102.6945 s, kick #44 18.9 % [KEY: true peak cable force of this kick]: TRUE cable force 171.2 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 17.0 N*m
  - Sim D defaults (assist on, ideal sensors), 102.9115 s, kick #44 28.0 %: TRUE cable force 71.9 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 7.1 N*m
  - Sim D defaults (assist on, ideal sensors), 103.0780 s, kick #44 35.0 %: TRUE cable force 18.4 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 1.8 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_ideal_range`

### e2_hx711_10sps_key.png
- Case: E2 load-cell ADC: HX711 @ 10 SPS
- Type: offscreen key frame, 1600x900, camera `knee_closeup_R`
- Run: `run(adc=SincADC(10, 4, noise_N=50e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 10 SPS"]`
- Sim time / kick: 102.6955 s, kick #44 at 18.9 % (KEY: true peak cable force of this kick)
- Values shown: TRUE cable force 272.6 N; reading the controller sees 124.9 N; reading - true -147.7 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 27.0 N*m
- Check: kick #44 true peak (N) vs e2_adc.json cable_peak (SD 28.1 N): 272.58 here vs 259.38 reference (+5.1 %) -- single kick vs the 20-kick mean of per-kick, 1 %-phase-bin-averaged peaks (binning lowers peaks; kick-to-kick SD is about 29 N)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_hx711_10sps_key`

### e2_hx711_10sps_range.png
- Case: E2 load-cell ADC: HX711 @ 10 SPS
- Type: offscreen range sheet, 6 tiles of 800x450, camera `knee_closeup_R`
- Run(s): `run(adc=SincADC(10, 4, noise_N=50e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 10 SPS"]`
- Range: E2 load-cell ADC: HX711 @ 10 SPS | kick #44 (102.246-104.624 s), 0-35 % of the kick | border = true peak cable force | frames at 0.0-35.0 % of the kick
- Values shown, per tile:
  - HX711 @ 10 SPS, 102.2460 s, kick #44 0.0 %: TRUE cable force 13.9 N; reading the controller sees 13.6 N; reading - true -0.3 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 1.4 N*m
  - HX711 @ 10 SPS, 102.4120 s, kick #44 7.0 %: TRUE cable force 127.3 N; reading the controller sees 20.4 N; reading - true -106.9 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 12.6 N*m
  - HX711 @ 10 SPS, 102.5785 s, kick #44 14.0 %: TRUE cable force 223.9 N; reading the controller sees 62.9 N; reading - true -161.0 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 22.2 N*m
  - HX711 @ 10 SPS, 102.6955 s, kick #44 18.9 % [KEY: true peak cable force of this kick]: TRUE cable force 272.6 N; reading the controller sees 124.9 N; reading - true -147.7 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 27.0 N*m
  - HX711 @ 10 SPS, 102.9115 s, kick #44 28.0 %: TRUE cable force 90.6 N; reading the controller sees 240.9 N; reading - true +150.3 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 9.0 N*m
  - HX711 @ 10 SPS, 103.0780 s, kick #44 35.0 %: TRUE cable force 8.3 N; reading the controller sees 179.3 N; reading - true +171.0 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 0.8 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_hx711_10sps_range`

### e2_hx711_80sps_key.png
- Case: E2 load-cell ADC: HX711 @ 80 SPS
- Type: offscreen key frame, 1600x900, camera `knee_closeup_R`
- Run: `run(adc=SincADC(80, 4, noise_N=90e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 80 SPS"]`
- Sim time / kick: 102.6945 s, kick #44 at 18.9 % (KEY: true peak cable force of this kick)
- Values shown: TRUE cable force 174.3 N; reading the controller sees 168.7 N; reading - true -5.5 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 17.3 N*m
- Check: kick #44 true peak (N) vs e2_adc.json cable_peak (SD 29.2 N): 174.29 here vs 157.72 reference (+10.5 %) -- single kick vs the 20-kick mean of per-kick, 1 %-phase-bin-averaged peaks (binning lowers peaks; kick-to-kick SD is about 29 N)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_hx711_80sps_key`

### e2_hx711_80sps_range.png
- Case: E2 load-cell ADC: HX711 @ 80 SPS
- Type: offscreen range sheet, 6 tiles of 800x450, camera `knee_closeup_R`
- Run(s): `run(adc=SincADC(80, 4, noise_N=90e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 80 SPS"]`
- Range: E2 load-cell ADC: HX711 @ 80 SPS | kick #44 (102.246-104.624 s), 0-35 % of the kick | border = true peak cable force | frames at 0.0-35.0 % of the kick
- Values shown, per tile:
  - HX711 @ 80 SPS, 102.2460 s, kick #44 0.0 %: TRUE cable force 13.9 N; reading the controller sees 13.9 N; reading - true +0.0 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 1.4 N*m
  - HX711 @ 80 SPS, 102.4120 s, kick #44 7.0 %: TRUE cable force 84.9 N; reading the controller sees 71.0 N; reading - true -13.9 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 8.4 N*m
  - HX711 @ 80 SPS, 102.5785 s, kick #44 14.0 %: TRUE cable force 148.5 N; reading the controller sees 140.5 N; reading - true -8.0 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 14.7 N*m
  - HX711 @ 80 SPS, 102.6945 s, kick #44 18.9 % [KEY: true peak cable force of this kick]: TRUE cable force 174.3 N; reading the controller sees 168.7 N; reading - true -5.5 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 17.3 N*m
  - HX711 @ 80 SPS, 102.9115 s, kick #44 28.0 %: TRUE cable force 71.5 N; reading the controller sees 89.0 N; reading - true +17.5 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 7.1 N*m
  - HX711 @ 80 SPS, 103.0780 s, kick #44 35.0 %: TRUE cable force 15.4 N; reading the controller sees 20.3 N; reading - true +4.9 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 1.5 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_hx711_80sps_range`

### e2_ads1220_1000sps_key.png
- Case: E2 load-cell ADC: ADS1220 @ 1000 SPS
- Type: offscreen key frame, 1600x900, camera `knee_closeup_R`
- Run: `run(adc=SincADC(1000, 1, noise_N=700e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["ADS1220 @ 1000 SPS"]`
- Sim time / kick: 102.6945 s, kick #44 at 18.9 % (KEY: true peak cable force of this kick)
- Values shown: TRUE cable force 171.1 N; reading the controller sees 171.1 N; reading - true +0.0 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 16.9 N*m
- Check: kick #44 true peak (N) vs e2_adc.json cable_peak (SD 29.2 N): 171.06 here vs 154.01 reference (+11.1 %) -- single kick vs the 20-kick mean of per-kick, 1 %-phase-bin-averaged peaks (binning lowers peaks; kick-to-kick SD is about 29 N)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_ads1220_1000sps_key`

### e2_ads1220_1000sps_range.png
- Case: E2 load-cell ADC: ADS1220 @ 1000 SPS
- Type: offscreen range sheet, 6 tiles of 800x450, camera `knee_closeup_R`
- Run(s): `run(adc=SincADC(1000, 1, noise_N=700e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["ADS1220 @ 1000 SPS"]`
- Range: E2 load-cell ADC: ADS1220 @ 1000 SPS | kick #44 (102.246-104.624 s), 0-35 % of the kick | border = true peak cable force | frames at 0.0-35.0 % of the kick
- Values shown, per tile:
  - ADS1220 @ 1000 SPS, 102.2460 s, kick #44 0.0 %: TRUE cable force 13.9 N; reading the controller sees 13.8 N; reading - true -0.0 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 1.4 N*m
  - ADS1220 @ 1000 SPS, 102.4120 s, kick #44 7.0 %: TRUE cable force 83.6 N; reading the controller sees 83.5 N; reading - true -0.1 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 8.3 N*m
  - ADS1220 @ 1000 SPS, 102.5785 s, kick #44 14.0 %: TRUE cable force 146.1 N; reading the controller sees 145.9 N; reading - true -0.2 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 14.5 N*m
  - ADS1220 @ 1000 SPS, 102.6945 s, kick #44 18.9 % [KEY: true peak cable force of this kick]: TRUE cable force 171.1 N; reading the controller sees 171.1 N; reading - true +0.0 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 16.9 N*m
  - ADS1220 @ 1000 SPS, 102.9115 s, kick #44 28.0 %: TRUE cable force 71.4 N; reading the controller sees 71.7 N; reading - true +0.3 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 7.1 N*m
  - ADS1220 @ 1000 SPS, 103.0780 s, kick #44 35.0 %: TRUE cable force 17.6 N; reading the controller sees 17.6 N; reading - true +0.0 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 1.7 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_ads1220_1000sps_range`

### e2_compare_4adc_same_instant.png
- Case: E2 load-cell ADC (4 cases)
- Type: offscreen range sheet, 4 tiles of 800x450, camera `knee_closeup_R`
- Run(s): `run(log=True)`, `run(adc=SincADC(10, 4, noise_N=50e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 10 SPS"]`, `run(adc=SincADC(80, 4, noise_N=90e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 80 SPS"]`, `run(adc=SincADC(1000, 1, noise_N=700e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["ADS1220 @ 1000 SPS"]`
- Range: E2: the four ADC cases at the same instant, t = 102.6955 s | = true peak of the HX711 @ 10 SPS case, kick #44 (102.246-104.624 s) | same seed, same kick
- Values shown, per tile:
  - Sim D defaults (assist on, ideal sensors), 102.6955 s, kick #44 18.9 %: TRUE cable force 171.1 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 16.9 N*m
  - HX711 @ 10 SPS, 102.6955 s, kick #44 18.9 %: TRUE cable force 272.6 N; reading the controller sees 124.9 N; reading - true -147.7 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 27.0 N*m
  - HX711 @ 80 SPS, 102.6955 s, kick #44 18.9 %: TRUE cable force 174.2 N; reading the controller sees 168.7 N; reading - true -5.4 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 17.2 N*m
  - ADS1220 @ 1000 SPS, 102.6955 s, kick #44 18.9 %: TRUE cable force 171.0 N; reading the controller sees 171.0 N; reading - true +0.1 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 16.9 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e2_compare_4adc_same_instant`

### e3_icm42688p_key.png
- Case: E3 IMU trigger: ICM-42688-P, tau 0.5 s
- Type: offscreen key frame, 1600x900, camera `overview`
- Run: `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5))`
- Sim time / kick: 104.3755 s, kick #44 at 89.6 % (TRIGGER (controller detected the PD point))
- Values shown: knee angle TRUE 46.27 deg; knee angle IMU (controller) 45.36 deg; IMU error -0.91 deg; IMU theta_k - theta_k-2 +0.78 deg  (trigger: 45<theta<75, 0..1)
- Check: this frame IMU error -0.91 deg; e3_imu.json knee_err_rms 1.09 deg, trigger 89.7 +/- 0.28 %
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e3_icm42688p_key`

### e3_icm42688p_range.png
- Case: E3 IMU trigger: ICM-42688-P, tau 0.5 s
- Type: offscreen range sheet, 6 tiles of 800x450, camera `overview`
- Run(s): `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5))`
- Range: E3 IMU trigger: ICM-42688-P, tau 0.5 s | kick #44 (102.246-104.624 s), requested 85-95 % of the kick | border = TRIGGER | frames at 85.0-95.0 % of the kick
- Values shown, per tile:
  - ICM-42688-P, tau 0.5 s, 104.2675 s, kick #44 85.0 %: knee angle TRUE 37.61 deg; knee angle IMU (controller) 36.67 deg; IMU error -0.94 deg; IMU theta_k - theta_k-2 +0.78 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 104.3150 s, kick #44 87.0 %: knee angle TRUE 41.45 deg; knee angle IMU (controller) 40.23 deg; IMU error -1.23 deg; IMU theta_k - theta_k-2 +0.80 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 104.3755 s, kick #44 89.6 % [TRIGGER (controller detected the PD point)]: knee angle TRUE 46.27 deg; knee angle IMU (controller) 45.36 deg; IMU error -0.91 deg; IMU theta_k - theta_k-2 +0.78 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 104.4100 s, kick #44 91.0 %: knee angle TRUE 48.85 deg; knee angle IMU (controller) 47.65 deg; IMU error -1.20 deg; IMU theta_k - theta_k-2 +0.75 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 104.4575 s, kick #44 93.0 %: knee angle TRUE 52.25 deg; knee angle IMU (controller) 51.34 deg; IMU error -0.91 deg; IMU theta_k - theta_k-2 +0.73 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 104.5050 s, kick #44 95.0 %: knee angle TRUE 55.75 deg; knee angle IMU (controller) 54.71 deg; IMU error -1.04 deg; IMU theta_k - theta_k-2 +0.76 deg  (trigger: 45<theta<75, 0..1)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e3_icm42688p_range`

### e3_icm42688p_softtissue_key.png
- Case: E3 IMU trigger: ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue
- Type: offscreen key frame, 1600x900, camera `overview`
- Run: `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5, slow_err_deg=SOFT_TISSUE_DEG))`
- Sim time / kick: 104.2255 s, kick #44 at 83.2 % (TRIGGER (controller detected the PD point))
- Values shown: knee angle TRUE 34.29 deg; knee angle IMU (controller) 45.52 deg; IMU error +11.23 deg; IMU theta_k - theta_k-2 +0.33 deg  (trigger: 45<theta<75, 0..1)
- Check: this frame IMU error +11.23 deg; e3_imu.json knee_err_rms 5.03 deg, trigger 90.3 +/- 2.75 %
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e3_icm42688p_softtissue_key`

### e3_icm42688p_softtissue_range.png
- Case: E3 IMU trigger: ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue
- Type: offscreen range sheet, 6 tiles of 800x450, camera `overview`
- Run(s): `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5, slow_err_deg=SOFT_TISSUE_DEG))`
- Range: E3 IMU trigger: ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue | kick #44 (102.246-104.624 s), requested 85-95 % of the kick | border = TRIGGER | frames at 83.2-93.0 % of the kick
- Values shown, per tile:
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.2255 s, kick #44 83.2 % [TRIGGER (controller detected the PD point)]: knee angle TRUE 34.29 deg; knee angle IMU (controller) 45.52 deg; IMU error +11.23 deg; IMU theta_k - theta_k-2 +0.33 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.2675 s, kick #44 85.0 %: knee angle TRUE 37.61 deg; knee angle IMU (controller) 51.55 deg; IMU error +13.94 deg; IMU theta_k - theta_k-2 +0.87 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.3150 s, kick #44 87.0 %: knee angle TRUE 41.45 deg; knee angle IMU (controller) 51.66 deg; IMU error +10.21 deg; IMU theta_k - theta_k-2 -0.05 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.3625 s, kick #44 89.0 %: knee angle TRUE 45.26 deg; knee angle IMU (controller) 57.07 deg; IMU error +11.81 deg; IMU theta_k - theta_k-2 +1.91 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.4100 s, kick #44 91.0 %: knee angle TRUE 48.85 deg; knee angle IMU (controller) 52.80 deg; IMU error +3.95 deg; IMU theta_k - theta_k-2 -0.03 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.4575 s, kick #44 93.0 %: knee angle TRUE 52.25 deg; knee angle IMU (controller) 52.26 deg; IMU error +0.00 deg; IMU theta_k - theta_k-2 +1.51 deg  (trigger: 45<theta<75, 0..1)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e3_icm42688p_softtissue_range`

### e3_trigger_events_6kicks.png
- Case: E3 IMU trigger (2 cases)
- Type: offscreen range sheet, 12 tiles of 800x450, camera `overview`
- Run(s): `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5))`, `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5, slow_err_deg=SOFT_TISSUE_DEG))`
- Range: E3: trigger events of kicks #44-#49 (one row per kick, same seed) | trigger-phase SD over these 6 kicks: 0.22 % vs 4.09 %
- Values shown, per tile:
  - ICM-42688-P, tau 0.5 s, 104.3755 s, kick #44 89.6 % [TRIGGER at 89.6 % of kick]: knee angle TRUE 46.27 deg; knee angle IMU (controller) 45.36 deg; IMU error -0.91 deg; IMU theta_k - theta_k-2 +0.78 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 104.2255 s, kick #44 83.2 % [TRIGGER at 83.2 % of kick]: knee angle TRUE 34.29 deg; knee angle IMU (controller) 45.52 deg; IMU error +11.23 deg; IMU theta_k - theta_k-2 +0.33 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 106.7105 s, kick #45 90.0 % [TRIGGER at 90.0 % of kick]: knee angle TRUE 45.91 deg; knee angle IMU (controller) 45.13 deg; IMU error -0.78 deg; IMU theta_k - theta_k-2 +0.73 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 106.7255 s, kick #45 90.6 % [TRIGGER at 90.6 % of kick]: knee angle TRUE 46.96 deg; knee angle IMU (controller) 46.69 deg; IMU error -0.27 deg; IMU theta_k - theta_k-2 +0.66 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 108.9555 s, kick #46 89.9 % [TRIGGER at 89.9 % of kick]: knee angle TRUE 45.95 deg; knee angle IMU (controller) 45.08 deg; IMU error -0.87 deg; IMU theta_k - theta_k-2 +0.77 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 109.0055 s, kick #46 92.1 % [TRIGGER at 92.1 % of kick]: knee angle TRUE 49.61 deg; knee angle IMU (controller) 45.38 deg; IMU error -4.23 deg; IMU theta_k - theta_k-2 +0.18 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 111.3705 s, kick #47 89.5 % [TRIGGER at 89.5 % of kick]: knee angle TRUE 46.06 deg; knee angle IMU (controller) 45.21 deg; IMU error -0.85 deg; IMU theta_k - theta_k-2 +0.74 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 111.5255 s, kick #47 95.8 % [TRIGGER at 95.8 % of kick]: knee angle TRUE 57.01 deg; knee angle IMU (controller) 50.90 deg; IMU error -6.12 deg; IMU theta_k - theta_k-2 +0.94 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 113.8505 s, kick #48 89.8 % [TRIGGER at 89.8 % of kick]: knee angle TRUE 45.73 deg; knee angle IMU (controller) 45.02 deg; IMU error -0.71 deg; IMU theta_k - theta_k-2 +0.68 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 113.9105 s, kick #48 92.3 % [TRIGGER at 92.3 % of kick]: knee angle TRUE 49.53 deg; knee angle IMU (controller) 46.62 deg; IMU error -2.91 deg; IMU theta_k - theta_k-2 +0.92 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s, 115.9655 s, kick #49 90.1 % [TRIGGER at 90.1 % of kick]: knee angle TRUE 46.14 deg; knee angle IMU (controller) 45.16 deg; IMU error -0.98 deg; IMU theta_k - theta_k-2 +0.83 deg  (trigger: 45<theta<75, 0..1)
  - ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue, 116.0655 s, kick #49 94.9 % [TRIGGER at 94.9 % of kick]: knee angle TRUE 54.07 deg; knee angle IMU (controller) 51.21 deg; IMU error -2.86 deg; IMU theta_k - theta_k-2 +0.84 deg  (trigger: 45<theta<75, 0..1)
- Check: trigger-phase SD over 6 kicks 0.22 / 4.09 % vs e3_imu.json (kicks 4-52) 0.28 / 2.75 %
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e3_trigger_events_6kicks`

### e4_enc24_key.png
- Case: E4 encoder: encoder 24 bit (reference)
- Type: offscreen key frame, 1600x900, camera `actuators`
- Run: `run(enc_bits=24, log=True)`
- Sim time / kick: 103.3055 s, kick #44 at 44.6 % (KEY: largest local torque chatter of the kick (8-bit run))
- Values shown: motor torque -10.29 N*m; 10 ms moving mean +0.01 N*m; chatter = torque - mean -10.31 N*m; RMS chatter, +-10 ms 5.92 N*m; added by 8 bit (paired), +-10 ms 2.22 N*m RMS; controller cycle p 56.3 %  (return stroke, p 55-60 %)
- Check: RMS chatter (N*m) recomputed on e4's 40-60 s window vs e4_encoder.json: 1.36 here vs 1.36 reference (+0.0 %); kick #44 alone: 1.378 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e4_enc24_key`

### e4_enc8_key.png
- Case: E4 encoder: encoder 8 bit
- Type: offscreen key frame, 1600x900, camera `actuators`
- Run: `run(enc_bits=8, log=True)`
- Sim time / kick: 103.3055 s, kick #44 at 44.6 % (KEY: largest local torque chatter of the kick (8-bit run))
- Values shown: motor torque -10.80 N*m; 10 ms moving mean +0.16 N*m; chatter = torque - mean -10.96 N*m; RMS chatter, +-10 ms 6.32 N*m; added by 8 bit (paired), +-10 ms 2.22 N*m RMS; controller cycle p 56.3 %  (return stroke, p 55-60 %)
- Check: RMS chatter (N*m) recomputed on e4's 40-60 s window vs e4_encoder.json: 2.16 here vs 2.16 reference (+0.0 %); kick #44 alone: 2.170 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e4_enc8_key`

### e4_range_pm40ms_24bit_vs_8bit.png
- Case: E4 encoder (2 cases)
- Type: offscreen range sheet, 10 tiles of 800x450, camera `actuators`
- Run(s): `run(enc_bits=24, log=True)`, `run(enc_bits=8, log=True)`
- Range: E4 encoder | kick #44 (102.246-104.624 s) | -40..+40 ms around the largest 8-bit chatter (p = 56.3 %, return stroke, p 55-60 %) | kick RMS chatter 1.38 vs 2.17 N*m, added by 8 bit 1.68 N*m
- Values shown, per tile:
  - encoder 24 bit (reference), 103.2655 s, kick #44 42.9 %: motor torque +1.21 N*m; 10 ms moving mean +0.62 N*m; chatter = torque - mean +0.59 N*m; RMS chatter, +-10 ms 1.00 N*m; added by 8 bit (paired), +-10 ms 1.61 N*m RMS; controller cycle p 54.6 %  (assist, p 10-55 %)
  - encoder 8 bit, 103.2655 s, kick #44 42.9 %: motor torque +0.33 N*m; 10 ms moving mean +0.70 N*m; chatter = torque - mean -0.37 N*m; RMS chatter, +-10 ms 1.89 N*m; added by 8 bit (paired), +-10 ms 1.61 N*m RMS; controller cycle p 54.6 %  (assist, p 10-55 %)
  - encoder 24 bit (reference), 103.2855 s, kick #44 43.7 %: motor torque -10.23 N*m; 10 ms moving mean -5.56 N*m; chatter = torque - mean -4.66 N*m; RMS chatter, +-10 ms 5.47 N*m; added by 8 bit (paired), +-10 ms 0.65 N*m RMS; controller cycle p 55.5 %  (return stroke, p 55-60 %)
  - encoder 8 bit, 103.2855 s, kick #44 43.7 %: motor torque -10.13 N*m; 10 ms moving mean -5.79 N*m; chatter = torque - mean -4.34 N*m; RMS chatter, +-10 ms 5.51 N*m; added by 8 bit (paired), +-10 ms 0.65 N*m RMS; controller cycle p 55.5 %  (return stroke, p 55-60 %)
  - encoder 24 bit (reference), 103.3055 s, kick #44 44.6 % [KEY]: motor torque -10.29 N*m; 10 ms moving mean +0.01 N*m; chatter = torque - mean -10.31 N*m; RMS chatter, +-10 ms 5.92 N*m; added by 8 bit (paired), +-10 ms 2.22 N*m RMS; controller cycle p 56.3 %  (return stroke, p 55-60 %)
  - encoder 8 bit, 103.3055 s, kick #44 44.6 % [KEY]: motor torque -10.80 N*m; 10 ms moving mean +0.16 N*m; chatter = torque - mean -10.96 N*m; RMS chatter, +-10 ms 6.32 N*m; added by 8 bit (paired), +-10 ms 2.22 N*m RMS; controller cycle p 56.3 %  (return stroke, p 55-60 %)
  - encoder 24 bit (reference), 103.3255 s, kick #44 45.4 %: motor torque -10.28 N*m; 10 ms moving mean -0.06 N*m; chatter = torque - mean -10.22 N*m; RMS chatter, +-10 ms 5.92 N*m; added by 8 bit (paired), +-10 ms 1.00 N*m RMS; controller cycle p 57.2 %  (return stroke, p 55-60 %)
  - encoder 8 bit, 103.3255 s, kick #44 45.4 %: motor torque -11.51 N*m; 10 ms moving mean -0.02 N*m; chatter = torque - mean -11.49 N*m; RMS chatter, +-10 ms 6.00 N*m; added by 8 bit (paired), +-10 ms 1.00 N*m RMS; controller cycle p 57.2 %  (return stroke, p 55-60 %)
  - encoder 24 bit (reference), 103.3455 s, kick #44 46.2 %: motor torque -10.28 N*m; 10 ms moving mean -0.06 N*m; chatter = torque - mean -10.22 N*m; RMS chatter, +-10 ms 5.92 N*m; added by 8 bit (paired), +-10 ms 1.88 N*m RMS; controller cycle p 58.0 %  (return stroke, p 55-60 %)
  - encoder 8 bit, 103.3455 s, kick #44 46.2 %: motor torque -11.30 N*m; 10 ms moving mean -0.13 N*m; chatter = torque - mean -11.17 N*m; RMS chatter, +-10 ms 6.21 N*m; added by 8 bit (paired), +-10 ms 1.88 N*m RMS; controller cycle p 58.0 %  (return stroke, p 55-60 %)
- Check: added chatter (N*m), kick #44 vs e4_encoder.json (40-60 s window): 1.68 here vs 1.67 reference (+0.3 %)
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" e4_range_pm40ms_24bit_vs_8bit`

### water_m0_full_key.png
- Case: Water load: no exo, water (1, 1)
- Type: offscreen key frame, 1600x900, camera `overview`
- Run: `run(mode=0, water=(1, 1))`
- Sim time / kick: 102.8575 s, kick #44 at 25.7 % (KEY: peak knee demand, strike phase)
- Values shown: knee demand (extensor) +44.1 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.8 deg
- Check: kick #44: demand 44.1 N*m, cable 0.0 N; run summary (20-kick mean): muscle_peak 46.0 N*m, cable_peak 0.0 N, motor_peak 0.38 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m0_full_key`

### water_m0_full_range.png
- Case: Water load: no exo, water (1, 1)
- Type: offscreen range sheet, 6 tiles of 800x450, camera `overview`
- Run(s): `run(mode=0, water=(1, 1))`
- Range: Water load: no exo, water (1, 1) | kick #44 (102.246-104.624 s), 0-50 % (strike phase) | border = peak knee demand | frames at 0.0-50.0 % of the kick
- Values shown, per tile:
  - no exo, water (1, 1), 102.2460 s, kick #44 0.0 %: knee demand (extensor) -7.8 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 61.3 deg
  - no exo, water (1, 1), 102.4835 s, kick #44 10.0 %: knee demand (extensor) +19.8 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 53.8 deg
  - no exo, water (1, 1), 102.7210 s, kick #44 20.0 %: knee demand (extensor) +37.2 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 41.6 deg
  - no exo, water (1, 1), 102.8575 s, kick #44 25.7 % [KEY: peak knee demand, strike phase]: knee demand (extensor) +44.1 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.8 deg
  - no exo, water (1, 1), 103.1970 s, kick #44 40.0 %: knee demand (extensor) +8.7 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 15.3 deg
  - no exo, water (1, 1), 103.4350 s, kick #44 50.0 %: knee demand (extensor) -8.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 9.7 deg
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m0_full_range`

### water_m0_low_key.png
- Case: Water load: no exo, water (0.5, 0.65)
- Type: offscreen key frame, 1600x900, camera `overview`
- Run: `run(mode=0, water=(0.5, 0.65))`
- Sim time / kick: 102.8560 s, kick #44 at 25.7 % (KEY: peak knee demand, strike phase)
- Values shown: knee demand (extensor) +29.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.5 deg
- Check: kick #44: demand 29.4 N*m, cable 0.0 N; run summary (20-kick mean): muscle_peak 30.3 N*m, cable_peak 0.0 N, motor_peak 0.38 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m0_low_key`

### water_m0_low_range.png
- Case: Water load: no exo, water (0.5, 0.65)
- Type: offscreen range sheet, 6 tiles of 800x450, camera `overview`
- Run(s): `run(mode=0, water=(0.5, 0.65))`
- Range: Water load: no exo, water (0.5, 0.65) | kick #44 (102.246-104.624 s), 0-50 % (strike phase) | border = peak knee demand | frames at 0.0-50.0 % of the kick
- Values shown, per tile:
  - no exo, water (0.5, 0.65), 102.2460 s, kick #44 0.0 %: knee demand (extensor) +6.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 61.7 deg
  - no exo, water (0.5, 0.65), 102.4835 s, kick #44 10.0 %: knee demand (extensor) +13.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 53.6 deg
  - no exo, water (0.5, 0.65), 102.7210 s, kick #44 20.0 %: knee demand (extensor) +26.0 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 41.4 deg
  - no exo, water (0.5, 0.65), 102.8560 s, kick #44 25.7 % [KEY: peak knee demand, strike phase]: knee demand (extensor) +29.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.5 deg
  - no exo, water (0.5, 0.65), 103.1970 s, kick #44 40.0 %: knee demand (extensor) +5.5 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 15.2 deg
  - no exo, water (0.5, 0.65), 103.4350 s, kick #44 50.0 %: knee demand (extensor) -8.2 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 9.7 deg
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m0_low_range`

### water_m2_full_key.png
- Case: Water load: assist on, water (1, 1)
- Type: offscreen key frame, 1600x900, camera `overview`
- Run: `run(log=True)`
- Sim time / kick: 102.9155 s, kick #44 at 28.2 % (KEY: peak knee demand, strike phase)
- Values shown: knee demand (extensor) +35.3 N*m; exo knee torque +6.9 N*m; cable force 69.9 N; motor torque +3.98 N*m; knee angle 28.6 deg
- Check: kick #44: demand 35.3 N*m, cable 69.9 N; run summary (20-kick mean): muscle_peak 37.9 N*m, cable_peak 154.2 N, motor_peak 10.80 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m2_full_key`

### water_m2_full_range.png
- Case: Water load: assist on, water (1, 1)
- Type: offscreen range sheet, 6 tiles of 800x450, camera `overview`
- Run(s): `run(log=True)`
- Range: Water load: assist on, water (1, 1) | kick #44 (102.246-104.624 s), 0-50 % (strike phase) | border = peak knee demand | frames at 0.0-50.0 % of the kick
- Values shown, per tile:
  - Sim D defaults (assist on, ideal sensors), 102.2460 s, kick #44 0.0 %: knee demand (extensor) -9.2 N*m; exo knee torque +1.4 N*m; cable force 13.9 N; motor torque +0.85 N*m; knee angle 61.3 deg
  - Sim D defaults (assist on, ideal sensors), 102.4835 s, kick #44 10.0 %: knee demand (extensor) +9.1 N*m; exo knee torque +11.4 N*m; cable force 114.8 N; motor torque +5.33 N*m; knee angle 53.6 deg
  - Sim D defaults (assist on, ideal sensors), 102.7210 s, kick #44 20.0 %: knee demand (extensor) +21.5 N*m; exo knee torque +15.8 N*m; cable force 159.7 N; motor torque +8.64 N*m; knee angle 41.3 deg
  - Sim D defaults (assist on, ideal sensors), 102.9155 s, kick #44 28.2 % [KEY: peak knee demand, strike phase]: knee demand (extensor) +35.3 N*m; exo knee torque +6.9 N*m; cable force 69.9 N; motor torque +3.98 N*m; knee angle 28.6 deg
  - Sim D defaults (assist on, ideal sensors), 103.1970 s, kick #44 40.0 %: knee demand (extensor) +7.4 N*m; exo knee torque +1.4 N*m; cable force 14.1 N; motor torque +0.41 N*m; knee angle 15.3 deg
  - Sim D defaults (assist on, ideal sensors), 103.4350 s, kick #44 50.0 %: knee demand (extensor) -9.2 N*m; exo knee torque +0.8 N*m; cable force 8.2 N; motor torque +0.01 N*m; knee angle 9.7 deg
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m2_full_range`

### water_m2_low_key.png
- Case: Water load: assist on, water (0.5, 0.65)
- Type: offscreen key frame, 1600x900, camera `overview`
- Run: `run(water=(0.5, 0.65))`
- Sim time / kick: 102.9155 s, kick #44 at 28.2 % (KEY: peak knee demand, strike phase)
- Values shown: knee demand (extensor) +20.7 N*m; exo knee torque +6.5 N*m; cable force 65.6 N; motor torque +3.79 N*m; knee angle 28.3 deg
- Check: kick #44: demand 20.7 N*m, cable 65.6 N; run summary (20-kick mean): muscle_peak 22.7 N*m, cable_peak 153.6 N, motor_peak 10.90 N*m
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m2_low_key`

### water_m2_low_range.png
- Case: Water load: assist on, water (0.5, 0.65)
- Type: offscreen range sheet, 6 tiles of 800x450, camera `overview`
- Run(s): `run(water=(0.5, 0.65))`
- Range: Water load: assist on, water (0.5, 0.65) | kick #44 (102.246-104.624 s), 0-50 % (strike phase) | border = peak knee demand | frames at 0.0-50.0 % of the kick
- Values shown, per tile:
  - assist on, water (0.5, 0.65), 102.2460 s, kick #44 0.0 %: knee demand (extensor) +5.0 N*m; exo knee torque +1.4 N*m; cable force 13.9 N; motor torque +0.84 N*m; knee angle 61.7 deg
  - assist on, water (0.5, 0.65), 102.4835 s, kick #44 10.0 %: knee demand (extensor) +3.1 N*m; exo knee torque +10.6 N*m; cable force 107.5 N; motor torque +4.94 N*m; knee angle 53.4 deg
  - assist on, water (0.5, 0.65), 102.7210 s, kick #44 20.0 %: knee demand (extensor) +11.1 N*m; exo knee torque +14.8 N*m; cable force 149.7 N; motor torque +8.13 N*m; knee angle 41.0 deg
  - assist on, water (0.5, 0.65), 102.9155 s, kick #44 28.2 % [KEY: peak knee demand, strike phase]: knee demand (extensor) +20.7 N*m; exo knee torque +6.5 N*m; cable force 65.6 N; motor torque +3.79 N*m; knee angle 28.3 deg
  - assist on, water (0.5, 0.65), 103.1970 s, kick #44 40.0 %: knee demand (extensor) +3.3 N*m; exo knee torque +2.3 N*m; cable force 23.5 N; motor torque +0.93 N*m; knee angle 15.2 deg
  - assist on, water (0.5, 0.65), 103.4350 s, kick #44 50.0 %: knee demand (extensor) -9.0 N*m; exo knee torque +0.8 N*m; cable force 8.2 N; motor torque +0.02 N*m; knee angle 9.7 deg
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_m2_low_range`

### water_compare_2x2_same_instant.png
- Case: Water load (4 cases)
- Type: offscreen range sheet, 4 tiles of 800x450, camera `overview`
- Run(s): `run(mode=0, water=(1, 1))`, `run(mode=0, water=(0.5, 0.65))`, `run(log=True)`, `run(water=(0.5, 0.65))`
- Range: Water-load sensitivity: four runs at the same instant, t = 102.8575 s | = peak knee demand of the no-exo full-water run, kick #44 (102.246-104.624 s) | same seed, same kinematics
- Values shown, per tile:
  - no exo, water (1, 1), 102.8575 s, kick #44 25.7 %: knee demand (extensor) +44.1 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.8 deg
  - no exo, water (0.5, 0.65), 102.8575 s, kick #44 25.7 %: knee demand (extensor) +29.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.4 deg
  - Sim D defaults (assist on, ideal sensors), 102.8575 s, kick #44 25.7 %: knee demand (extensor) +33.7 N*m; exo knee torque +9.7 N*m; cable force 98.4 N; motor torque +4.86 N*m; knee angle 32.5 deg
  - assist on, water (0.5, 0.65), 102.8575 s, kick #44 25.7 %: knee demand (extensor) +19.8 N*m; exo knee torque +9.1 N*m; cable force 92.3 N; motor torque +4.52 N*m; knee angle 32.2 deg
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_offscreen.py" water_compare_2x2_same_instant`

## Live viewer captures (mujoco.viewer.launch_passive, window-only Win32 PrintWindow)

### live_simD_baseline.png
- Case: Sim D baseline (assist on, ideal sensors)
- Run: `run(log=True)`, viewer camera `knee_closeup_R`
- Paused at 102.6945 s (physics step 205389), kick #44 at 18.9 % (KEY: peak cable force of this kick): true cable force 171.2 N; exo knee torque 17.0 N*m (0.212 N*m/kg); knee angle 42.8 deg; motor torque 8.2 N*m; controller cycle p 30.0 %
  - capture: live_simD_baseline.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_simD_baseline`

### live_e1_power_stage_assist_peak.png, live_e1_power_stage_return_stroke.png
- Case: E1 power stage
- Run: `run(log=True)`, viewer camera `actuators`
- Paused at 102.6905 s (physics step 205381), kick #44 at 18.7 % (assist peak): motor torque (output) +10.08 N*m   (limit 16); motor speed (output) +2.57 rad/s  (rotor  +147 rpm); phase current |tau|/(6*Kt) 18.9 A; peak |tau| within +-2.5 ms 10.08 N*m  (18.9 A, one 5 ms command step); cable force 170.3 N; controller cycle p 30.0 %  (assist, p 10-55 %)
  - capture: live_e1_power_stage_assist_peak.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Paused at 103.3955 s (physics step 206791), kick #44 at 48.3 % (max |motor torque| = peak phase current): motor torque (output) +16.00 N*m   (limit 16); motor speed (output) -16.34 rad/s  (rotor  -936 rpm); phase current |tau|/(6*Kt) 30.0 A; peak |tau| within +-2.5 ms 16.00 N*m  (30.0 A, one 5 ms command step); cable force 7.9 N; controller cycle p 60.2 %  (return stroke, p 55-60 %)
  - capture: live_e1_power_stage_return_stroke.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e1_power_stage`

### live_e2_ideal.png
- Case: E2 load-cell ADC: Ideal
- Run: `run(log=True)`, viewer camera `knee_closeup_R`
- Paused at 102.6945 s (physics step 205389), kick #44 at 18.9 % (KEY: true peak cable force of this kick): TRUE cable force 171.2 N; reading the controller sees ideal sensor: true force + 0.5 N noise; Eq.4 sample, 30 % key (last cycle) 163.9 N  (target 160 N); exo knee torque 17.0 N*m
  - capture: live_e2_ideal.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e2_ideal`

### live_e2_hx711_10sps.png
- Case: E2 load-cell ADC: HX711 @ 10 SPS
- Run: `run(adc=SincADC(10, 4, noise_N=50e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 10 SPS"]`, viewer camera `knee_closeup_R`
- Paused at 102.6955 s (physics step 205391), kick #44 at 18.9 % (KEY: true peak cable force of this kick): TRUE cable force 272.6 N; reading the controller sees 124.9 N; reading - true -147.7 N; Eq.4 sample, 30 % key (last cycle) 173.1 N  (target 160 N); exo knee torque 27.0 N*m
  - capture: live_e2_hx711_10sps.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e2_hx711_10sps`

### live_e2_hx711_80sps.png
- Case: E2 load-cell ADC: HX711 @ 80 SPS
- Run: `run(adc=SincADC(80, 4, noise_N=90e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["HX711 @ 80 SPS"]`, viewer camera `knee_closeup_R`
- Paused at 102.6945 s (physics step 205389), kick #44 at 18.9 % (KEY: true peak cable force of this kick): TRUE cable force 174.3 N; reading the controller sees 168.7 N; reading - true -5.5 N; Eq.4 sample, 30 % key (last cycle) 164.0 N  (target 160 N); exo knee torque 17.3 N*m
  - capture: live_e2_hx711_80sps.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e2_hx711_80sps`

### live_e2_ads1220_1000sps.png
- Case: E2 load-cell ADC: ADS1220 @ 1000 SPS
- Run: `run(adc=SincADC(1000, 1, noise_N=700e-3/UV_PER_N, lsb_N=CAP_N/2**23))  # ADCS["ADS1220 @ 1000 SPS"]`, viewer camera `knee_closeup_R`
- Paused at 102.6945 s (physics step 205389), kick #44 at 18.9 % (KEY: true peak cable force of this kick): TRUE cable force 171.1 N; reading the controller sees 171.1 N; reading - true +0.0 N; Eq.4 sample, 30 % key (last cycle) 164.1 N  (target 160 N); exo knee torque 16.9 N*m
  - capture: live_e2_ads1220_1000sps.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e2_ads1220_1000sps`

### live_e3_icm42688p.png
- Case: E3 IMU trigger: ICM-42688-P, tau 0.5 s
- Run: `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5))`, viewer camera `overview`
- Paused at 104.3755 s (physics step 208751), kick #44 at 89.6 % (TRIGGER (controller detected the PD point)): knee angle TRUE 46.27 deg; knee angle IMU (controller) 45.36 deg; IMU error -0.91 deg; IMU theta_k - theta_k-2 +0.78 deg  (trigger: 45<theta<75, 0..1)
  - capture: live_e3_icm42688p.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e3_icm42688p`

### live_e3_icm42688p_softtissue.png
- Case: E3 IMU trigger: ICM-42688-P, tau 0.5 s + 3.5 deg/segment soft tissue
- Run: `run(imu=ImuPair(**IMUS["TDK ICM-42688-P"], tau=0.5, slow_err_deg=SOFT_TISSUE_DEG))`, viewer camera `overview`
- Paused at 104.2255 s (physics step 208451), kick #44 at 83.2 % (TRIGGER (controller detected the PD point)): knee angle TRUE 34.29 deg; knee angle IMU (controller) 45.52 deg; IMU error +11.23 deg; IMU theta_k - theta_k-2 +0.33 deg  (trigger: 45<theta<75, 0..1)
  - capture: live_e3_icm42688p_softtissue.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e3_icm42688p_softtissue`

### live_e4_enc24.png
- Case: E4 encoder: encoder 24 bit (reference)
- Run: `run(enc_bits=24, log=True)`, viewer camera `actuators`
- Paused at 103.3055 s (physics step 206611), kick #44 at 44.6 % (largest local torque chatter (8-bit run)): motor torque -10.29 N*m; 10 ms moving mean +0.01 N*m; chatter = torque - mean -10.31 N*m; RMS chatter, +-10 ms 5.92 N*m; added by 8 bit (paired), +-10 ms 2.22 N*m RMS; controller cycle p 56.3 %  (return stroke, p 55-60 %)
  - capture: live_e4_enc24.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e4_enc24`

### live_e4_enc8.png
- Case: E4 encoder: encoder 8 bit
- Run: `run(enc_bits=8, log=True)`, viewer camera `actuators`
- Paused at 103.3055 s (physics step 206611), kick #44 at 44.6 % (largest local torque chatter (8-bit run)): motor torque -10.80 N*m; 10 ms moving mean +0.16 N*m; chatter = torque - mean -10.96 N*m; RMS chatter, +-10 ms 6.32 N*m; added by 8 bit (paired), +-10 ms 2.22 N*m RMS; controller cycle p 56.3 %  (return stroke, p 55-60 %)
  - capture: live_e4_enc8.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_e4_enc8`

### live_water_m0_full.png
- Case: Water load: no exo, water (1, 1)
- Run: `run(mode=0, water=(1, 1))`, viewer camera `overview`
- Paused at 102.8575 s (physics step 205715), kick #44 at 25.7 % (KEY: peak knee demand, strike phase): knee demand (extensor) +44.1 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.8 deg
  - capture: live_water_m0_full.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_water_m0_full`

### live_water_m0_low.png
- Case: Water load: no exo, water (0.5, 0.65)
- Run: `run(mode=0, water=(0.5, 0.65))`, viewer camera `overview`
- Paused at 102.8560 s (physics step 205712), kick #44 at 25.7 % (KEY: peak knee demand, strike phase): knee demand (extensor) +29.4 N*m; exo knee torque -0.0 N*m; cable force 0.0 N; motor torque -0.38 N*m; knee angle 32.5 deg
  - capture: live_water_m0_low.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_water_m0_low`

### live_water_m2_full.png
- Case: Water load: assist on, water (1, 1)
- Run: `run(log=True)`, viewer camera `overview`
- Paused at 102.9155 s (physics step 205831), kick #44 at 28.2 % (KEY: peak knee demand, strike phase): knee demand (extensor) +35.3 N*m; exo knee torque +6.9 N*m; cable force 69.9 N; motor torque +3.98 N*m; knee angle 28.6 deg
  - capture: live_water_m2_full.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_water_m2_full`

### live_water_m2_low.png
- Case: Water load: assist on, water (0.5, 0.65)
- Run: `run(water=(0.5, 0.65))`, viewer camera `overview`
- Paused at 102.9155 s (physics step 205831), kick #44 at 28.2 % (KEY: peak knee demand, strike phase): knee demand (extensor) +20.7 N*m; exo knee torque +6.5 N*m; cable force 65.6 N; motor torque +3.79 N*m; knee angle 28.3 deg
  - capture: live_water_m2_low.png, 1704x1002 px, window 'MuJoCo : underwater_knee_exoskeleton', non-blank check passed, state identical to the offscreen frame: True
- Check: run summary after the viewer run equals the offscreen run's: True
- Reproduce: `"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" "research\paper\render_scripts\make_viewer_shots.py" live_water_m2_low`
