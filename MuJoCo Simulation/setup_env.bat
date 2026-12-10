@echo off
cd /d "%~dp0"
rem Creates the 'mujoco' conda env from conda-forge only (no Anaconda-channel terms needed),
rem installs the Python packages, and regenerates the meshes and scenes.
call "%USERPROFILE%\miniconda3\Scripts\conda.exe" create -y -n mujoco --override-channels -c conda-forge python=3.11
"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" -m pip install -r requirements.txt
"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" make_parts.py
"%USERPROFILE%\miniconda3\envs\mujoco\python.exe" build_scene.py
pause
