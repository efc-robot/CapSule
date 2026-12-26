"""Build a fresh plan without connecting to a device."""

from pathlib import Path
from runpy import run_path


def call():
    source = Path(__file__).resolve().parents[2] / "ex001-transfer/0.1.0/skill.py"
    return run_path(str(source))["call"]("plush", (-0.015, -0.005, 0.009), -0.060)
