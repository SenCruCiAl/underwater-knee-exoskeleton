@echo off
cd /d "%~dp0"
if not exist "%USERPROFILE%\miniconda3\envs\mujoco\python.exe" (
  echo The mujoco conda environment is missing. Run setup_env.bat first.
  pause
  exit /b 1
)
"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" run_bench.py %*
if errorlevel 1 pause
