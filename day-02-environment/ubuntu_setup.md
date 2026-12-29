# Day 2 – Development Environment Setup (Ubuntu)

## 1. Update package information
```bash
sudo apt update
```

## 2. Install Python, pip, venv, Git and JupyterLab
```bash
sudo apt install python3 python3-pip python3-venv git -y
python3 -m pip install --user jupyterlab
```
If pip reports an externally-managed-environment restriction, use a virtual environment:
```bash
python3 -m venv ~/nvidia-week1-venv
source ~/nvidia-week1-venv/bin/activate
python -m pip install --upgrade pip
python -m pip install jupyterlab
```

## 3. Verify installations
```bash
python3 --version
git --version
jupyter lab --version
```
If using the virtual environment, activate it first and run `python --version`.

## 4. Record actual results
| Tool | Command | Actual output/version |
|---|---|---|
| Python | `python3 --version` | [Fill in] |
| pip | `python3 -m pip --version` | [Fill in] |
| Git | `git --version` | [Fill in] |
| JupyterLab | `jupyter lab --version` | [Fill in] |

**Installation date:** [DD-MM-YYYY]  
**Operating system:** Ubuntu [version]

## 5. Launch JupyterLab
```bash
jupyter lab
```
The command normally opens JupyterLab in a browser. Stop the server with Ctrl+C in the terminal when finished.

Take screenshots of the actual terminal outputs and save them in the `evidence/` folder.
