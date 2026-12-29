"""Report the Python, Jupyter, and Git tools available on this computer."""

import importlib.util
import shutil
import subprocess
import sys


def main():
    print(f"Python executable: {sys.executable}")
    print(f"Python version: {sys.version.split()[0]}")

    missing = []
    jupyter = shutil.which("jupyter")
    notebook_module = importlib.util.find_spec("notebook")
    if jupyter:
        result = subprocess.run(
            [jupyter, "--version"],
            check=False,
            capture_output=True,
            text=True,
        )
        print(f"Jupyter command: {jupyter}")
        print(result.stdout.strip() or result.stderr.strip())
        if result.returncode:
            missing.append("Jupyter command failed")
    elif notebook_module:
        print("Jupyter command: not on PATH; Python notebook module is installed")
    else:
        print("Jupyter: NOT DETECTED (command and notebook module unavailable)")
        missing.append("Jupyter")

    git = shutil.which("git")
    if git:
        result = subprocess.run(
            [git, "--version"],
            check=False,
            capture_output=True,
            text=True,
        )
        print(f"Git command: {git}")
        print(result.stdout.strip() or result.stderr.strip())
        if result.returncode:
            missing.append("Git version check failed")
    else:
        print("Git: NOT DETECTED")
        missing.append("Git")

    if missing:
        print("Verification incomplete: " + ", ".join(missing))
        return 1
    print("Verification complete: Python, Jupyter, and Git are available.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
