"""Check the Python and Git commands used by this beginner project."""

import shutil
import subprocess
import sys


def check_version(label, executable, arguments):
    path = shutil.which(executable)
    if not path:
        print(f"{label}: NOT DETECTED on PATH")
        return False
    result = subprocess.run(
        [path, *arguments],
        check=False,
        capture_output=True,
        text=True,
    )
    output = result.stdout.strip() or result.stderr.strip()
    print(f"{label} command: {path}")
    print(output)
    return result.returncode == 0


def main():
    print(f"Python executable: {sys.executable}")
    print(f"Python version: {sys.version.split()[0]}")
    python_ok = check_version("Python", sys.executable, ["--version"])
    git_ok = check_version("Git", "git", ["--version"])
    if not python_ok or not git_ok:
        print("Environment check incomplete; review the missing or failing tool above.")
        return 1
    print("Python and Git checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
