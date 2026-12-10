@echo off
REM Opens the solved OpenSim simulation in the 3D viewer.
set E=%USERPROFILE%\miniconda3\envs\opensim
set PATH=%E%;%E%\Library\bin;%E%\Library\mingw-w64\bin;%E%\Scripts;%PATH%
cd /d "%~dp0"
"%E%\python.exe" view_simulation.py %*
pause
