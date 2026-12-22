"""Exercise actual public wrapper and selected archived methods with a fake host."""
import json
from pathlib import Path
import sys
from skill import call
sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
try:
    from scripts.sim_expert_offline_fixture import Host, PlanningFailed, expert_imports
finally:
    sys.path.pop(0)

def main():
    host=Host()
    with expert_imports():

        if call(host,"right") is not None or host.commands!=[{"right_gripper":[[0.]]}]*15:
            raise ValueError("Close command differs")
        try:call(host,"absent")
        except KeyError:rejected="KeyError"
        else:raise ValueError("Unknown arm accepted")
        print(json.dumps(dict(passed=True,command_gap_m=0.,steps=len(host.commands),rejected=rejected)))

if __name__=="__main__":main()
