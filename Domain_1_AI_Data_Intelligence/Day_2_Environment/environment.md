# Day 2 — Environment Setup

## Objective
Check the Python interpreter, Jupyter, and Git, then prepare a small Python notebook.

## Concepts covered
Interpreter and executable, version checks, notebook, and reproducible environment notes.

## Explanation
Run `python verify_environment.py` in this folder. It reports what is found and exits nonzero if Jupyter or Git is missing. A notebook file is prepared under `../notebooks/`; select a Python kernel in VS Code before running its code cells.

## Practical exercises
1. Run `python --version`, `git --version`, and `python verify_environment.py`.
2. Open `../notebooks/day_2_python_environment.ipynb` in VS Code.
3. Select a Python kernel and run each code cell. If no kernel is offered, install/enable Jupyter only after checking your local setup and organizer rules.

## Source code
See `verify_environment.py`; the notebook contains short examples.

## Sample input
No input is required. Commands: `python verify_environment.py`, `python --version`, `git --version`.

## Expected output
Python and Git version strings and an explicit Jupyter availability result. The notebook should display a greeting, variable types, and a calculation when run.

## Actual execution result
Checked in the opened workspace on 29-12-2026: Python **3.14.3** and Git **2.51.0.windows.1**. `jupyter` was not on PATH; `notebook` and `jupyterlab` packages were not found. `verify_environment.py` consequently reports incomplete verification (expected in this environment). Notebook execution is pending because no Jupyter installation/kernel was detected.

## What I learned
Student reflection: pending. Explain the difference between having a `.ipynb` file and having an available notebook kernel.

## Challenges faced
Jupyter is not discoverable in this environment; resolve this on the student's machine before claiming notebook execution.

## Evidence screenshot placeholder
`[Capture your actual terminal showing the version checks and Jupyter status; do not fabricate output.]`

## Completion status
**In progress.** Python/Git versions verified; Jupyter and notebook execution remain pending.
