# Computer Science Study

A personal workspace for C, C++, Python, and introductory machine-learning coursework.

## Structure

- `Languages/C language/` - C and C++ exercises.
- `Languages/python/Bro_Code/` - Python course exercises.
- `Machine-Learning/01-Numpy/` - NumPy lessons.
- `Machine-Learning/02-Pandas/` - Pandas lessons and data examples.
- `Machine-Learning/03-Matplotlib/` - Matplotlib course material.
- `Machine-Learning/notebooks/` - Jupyter notebooks.
- `Machine-Learning/datasets/` and `Machine-Learning/projects/` - datasets and projects.

## Set up the Python machine-learning environment

Use Python 3.12 and run these commands from the workspace root in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-ml.txt
```

Install the VS Code Python and Jupyter extensions, then select `.venv` as the Python interpreter and notebook kernel. `ipykernel` supplies the notebook kernel without installing the full JupyterLab distribution. To run an example without activating the environment:

```powershell
& ".\.venv\Scripts\python.exe" ".\Machine-Learning\01-Numpy\01.py"
```

The `.venv` directory is local to this machine and excluded from Git. The video lessons and compiled executables are also ignored, so they are not backed up in the repository.

## Run C and C++ examples

Install MinGW-w64 and ensure `gcc` and `g++` are available on `PATH`. Compile each example from its containing directory, for example:

```powershell
Push-Location ".\Languages\C language"
gcc -Wall ".\01_Hello_world.c" -o aout.exe
if ($LASTEXITCODE -eq 0) { .\aout.exe }
Pop-Location
```
