"""Run the offline fixture without a device or simulation host."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    tests = Path(__file__).resolve().parents[4] / "tests"
    subprocess.run([sys.executable, "-B", "-m", "unittest",
                    "test_ex001_tabletop.Tabletop.test_sim_stop"], cwd=tests, check=True)
