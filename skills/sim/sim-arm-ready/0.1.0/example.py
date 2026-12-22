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

        host.held={"left":{}}
        if call(host) is not None or host.plans!=[[.2,0.]] or host.commands!=[{"right_gripper":[[.06]]}]*15:
            raise ValueError("Ready or held-arm exclusion differs")
        denied=Host();denied.held={"left":{}};denied.solver("right").fail=True
        call(denied)
        if denied.commands or denied.plans or denied.notes!=[dict(name="not ready",arm="right",reason="synthetic planning refusal")]:
            raise ValueError("Planning refusal was not skipped")
        print(json.dumps(dict(passed=True,ready_goal_rad=host.plans[0],held_arm_untouched=True,opened="right",rejected=denied.notes[0])))

if __name__=="__main__":main()
