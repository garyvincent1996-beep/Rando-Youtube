"""Reusable local error-finding checks for the YouTube Rando project.

Run from the repository root with:
    py tools/error_check_template.py

This script is intentionally dependency-light so it can run before pytest.
"""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run_check(name, command):
    print(f"\n[{name}]")
    result = subprocess.run(command, cwd=ROOT, text=True)
    if result.returncode:
        print(f"FAILED: {' '.join(command)}")
        return False
    print("PASSED")
    return True


def main():
    checks = [
        ("Python syntax", [sys.executable, "-m", "compileall", "-q", "backEnd"]),
        ("Automated tests", [sys.executable, "-m", "pytest", "-q"]),
    ]

    passed = all(run_check(name, command) for name, command in checks)

    if not passed:
        print("\nError checks found a problem. Review the first failed command above.")
        return 1

    print("\nAll error checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
