"""Offline verification entrypoint for repository checks that can run without hardware."""

import argparse
import ast
import math
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def check_offline():
    commands = [
        [sys.executable, "-B", str(ROOT / "skills/shared/pixel-error/1.0.0/example.py")],
        [sys.executable, "-B", str(ROOT / "skills/sim/ex001-tower-real2sim-replay/0.1.0/skill.py"), "--verify"],
    ]
    for index, command in enumerate(commands):
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        print(result.stdout, end="")
        if result.returncode:
            print(result.stderr, file=sys.stderr)
            return False
        if index == 0:
            expected = json.loads((ROOT / "skills/shared/pixel-error/1.0.0/evidence/validation.json").read_text())
            try:
                actual = ast.literal_eval(result.stdout.strip())
                for field, value in expected["expected_output"].items():
                    if not math.isclose(actual[field], value, rel_tol=1e-9, abs_tol=1e-9):
                        raise ValueError(f"pixel-error {field} mismatch")
                if not math.isclose(actual["error_norm_px"], expected["expected_error_norm_px"], rel_tol=1e-9, abs_tol=1e-9):
                    raise ValueError("pixel-error norm mismatch")
            except (ValueError, SyntaxError, KeyError, TypeError) as exc:
                print(exc, file=sys.stderr)
                return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", choices=["offline"], required=True)
    args = parser.parse_args()
    if args.scope == "offline":
        raise SystemExit(0 if check_offline() else 1)


if __name__ == "__main__":
    main()
