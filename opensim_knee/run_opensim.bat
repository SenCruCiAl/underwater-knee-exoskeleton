@echo off
REM Runs the OpenSim Moco knee-exosuit simulation with the conda "opensim" environment.
set E=%USERPROFILE%\miniconda3\envs\opensim
set PATH=%E%;%E%\Library\bin;%E%\Library\mingw-w64\bin;%E%\Scripts;%PATH%
cd /d "%~dp0"
"%E%\python.exe" run_moco.py %*
pause
