@echo off
REM Experiments E1-E10 on top of Simulation D (MuJoCo), then the figures and a determinism check.
REM   run_experiments.bat          full run (several hours on 4 workers; set E5_WORKERS, ~1.5 GB each)
REM   run_experiments.bat smoke    smoke test (~1 min): stored-result checksums, E1, 3-case determinism rerun
REM Uses the conda env made by "MuJoCo Simulation\setup_env.bat" (%USERPROFILE%\miniconda3\envs\mujoco).
cd /d "%~dp0"
set PY=%USERPROFILE%\miniconda3\envs\mujoco\python.exe
if /i "%~1"=="smoke" goto :smoke
for %%s in (e1_power_stage e2_loadcell_adc e3_imu_trigger e4_encoder e5_robustness e6_reduced_models e7_other_exosuits e8_audit_reruns e9_revisions e10_editor_tasks fig_e10 make_figures check_determinism) do (
  echo == %%s
  "%PY%" %%s.py || goto :err
)
echo.
echo Done. Results and figures are in results\ ; the write-up is REPORT_experiments.md
pause
exit /b 0
:smoke
"%PY%" -c "import hashlib,sys;b=[l.split(None,1) for l in open('results/SHA256SUMS')];bad=[f.strip() for h,f in b if hashlib.sha256(open('results/'+f.strip().lstrip('*'),'rb').read()).hexdigest()!=h];print('checksum mismatch:',bad) if bad else print('checksums OK');sys.exit(bool(bad))" || goto :err
"%PY%" e1_power_stage.py || goto :err
"%PY%" check_determinism.py || goto :err
echo Smoke test passed.
pause
exit /b 0
:err
echo A step failed - see the message above.
pause
exit /b 1
