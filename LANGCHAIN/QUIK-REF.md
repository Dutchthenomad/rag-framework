# Lab Spin Up Quick Reference

In the bottom left corner of VSC, there is a "><" looking button. Click it and select "Connect to WSL". You can also use the Ctrl+Alt+O shortcut. 
Click Open Folder in the File dropdown and then select local to view your desktop files. 
Checklist

Ensure WSL (Ubuntu) is running
Open the project inside WSL (recommended: work on WSL FS, not directly on OneDrive)
Activate the project's .venv
Start JupyterLab and open localhost:8888 in Windows
Troubleshoot common issues (missing venv, token, file locks)
Quick reference (WSL / bash)

Open WSL and go to the project (recommended copy into WSL for best performance):

# start WSL shell (from Windows PowerShell)wsl -d Ubuntu# recommended: if you haven't copied the repo into WSL, do that once:mkdir -p ~/projectscp -r /mnt/c/Users/nomad/OneDrive/Desktop/LANGCHAIN/langchain-vscode-starter ~/projects/cd ~/projects/langchain-vscode-starter
If the venv already exists, activate + start JupyterLab:

# activate venvsource .venv/bin/activate# start JupyterLab (no browser; accessible from Windows via http://localhost:8888)jupyter lab --no-browser --ip=0.0.0.0 --port=8888# If you want to disable the token for convenience on your local machine:# jupyter lab --no-browser --ip=0.0.0.0 --port=8888 --ServerApp.token=''
If the venv is missing (one-line recover)

# create venv, install deps, register kernel (run from repo root)python3 -m venv .venvsource .venv/bin/activatepython -m pip install --upgrade pippip install -r requirements.txtpython -m ipykernel install --user --name langchain-wsl --display-name "LangChain (WSL .venv)"jupyter lab --no-browser --ip=0.0.0.0 --port=8888
Open from Windows

In a Windows browser go to http://localhost:8888 and paste the token shown in the WSL terminal (or use the server URL printed by Jupyter).
Better UX: open the repo in VS Code via Remote - WSL (install extension once), then use the Jupyter extension / kernel picker.
Optional: Start JupyterLab from PowerShell using Docker (if you prefer container)


# run from Windows PowerShell in repo root (mount repo into container)docker run --rm -p 8888:8888 `  -v "${PWD}:/home/jovyan/work" `  -e JUPYTER_ENABLE_LAB=1 `  jupyter/datascience-notebook:latest start.sh jupyter lab --LabApp.token='' --LabApp.allow_origin='*'
Notes: use Docker Desktop with WSL2 backend for best Windows integration.

Small troubleshooting cheats

Confirm Python in WSL: python3 --version
Confirm venv active: which python (should point to .venv/bin/python)
See Jupyter token in terminal output or run: jupyter server list
Kill stale Jupyter: pkill -f jupyter (in WSL) or find/kill process in the terminal
If OneDrive causes locked files or slow I/O, move the project into WSL FS (~/projects) as shown.
