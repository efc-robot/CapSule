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

        if call(host,"left") is not None or len(host.commands)!=15 or host.commands[0]!={"left_gripper":[[.06]]}:
            raise ValueError("Default/clipped gap differs")
        host.commands.clear()
        call(host,"left",.021)
        if host.commands!=[{"left_gripper":[[.021]]}]:
            raise ValueError("Already-open branch differs")
        try:call(host,"absent",.03)
        except KeyError:rejected="KeyError"
        else:raise ValueError("Unknown arm accepted")
        print(json.dumps(dict(passed=True,default_clipped_gap_m=.06,default_steps=15,near_gap_m=.021,near_steps=1,rejected=rejected)))

if __name__=="__main__":main()
