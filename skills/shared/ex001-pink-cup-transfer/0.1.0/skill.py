"""Build a fresh plan without connecting to a device."""

from pathlib import Path
from runpy import run_path


def call():
    source = Path(__file__).resolve().parents[2] / "ex001-transfer/0.1.0/skill.py"
    return run_path(str(source))["call"]("cup", (0, -0.008, 0.030), 0.030)
