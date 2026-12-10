@echo off
REM Semiconductor experiments E1-E9 on top of Simulation D (MuJoCo). E1-E4 take about 12 minutes; E5 (multi-seed) takes much longer.
REM Uses the same conda env as "MuJoCo Simulation" (%USERPROFILE%\miniconda3\envs\mujoco).
cd /d "%~dp0"
set PY=%USERPROFILE%\miniconda3\envs\mujoco\python.exe
"%PY%" e1_power_stage.py || goto :err
"%PY%" e2_loadcell_adc.py || goto :err
"%PY%" e3_imu_trigger.py || goto :err
"%PY%" e4_encoder.py || goto :err
"%PY%" e5_robustness.py || goto :err
"%PY%" e6_reduced_models.py || goto :err
"%PY%" e7_other_exosuits.py || goto :err
"%PY%" e8_audit_reruns.py || goto :err
"%PY%" e9_revisions.py || goto :err
"%PY%" make_figures.py || goto :err
echo.
echo Done. Results and figures are in results\ ; the write-up is REPORT_experiments.md
pause
exit /b 0
:err
echo An experiment failed - see the message above.
pause
exit /b 1
