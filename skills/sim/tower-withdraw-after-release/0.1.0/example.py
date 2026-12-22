"""Execute the archived tower contract with deterministic offline host feedback."""
import json
from pathlib import Path
import sys
import numpy as np
from skill import call
sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
try:
    from scripts.tower_offline_fixture import Runtime, folder, planner_fixture, strategy_fixture, box, status
finally:
    sys.path.pop(0)

def main():
    with folder() as p:
        rt=Runtime(p)
        with planner_fixture(rt):
            result=call(rt,["left_arm"],protect=["left_support"],return_home=True)
            if result["status"]!="completed" or result["actions_used"]!=2 or not result["postconditions"]["protected_structure"]["left_support"]["stable"]:
                raise ValueError("Withdrawal differs: "+str(status(result)))
            rt.disturb=True
            denied=call(rt,["left_arm"],protect=["left_support"],return_home=False)
            if denied["status"]!="execution_failed" or "disturbed protected structure" not in denied["reason"]:
                raise ValueError("Structure disturbance accepted")
            rt.held="block"
            held=call(rt,["left_arm"],protect=["left_support"])
            if held["status"]!="inapplicable" or held["actions_used"]:
                raise ValueError("Held withdrawal accepted")
        print(json.dumps(dict(passed=True,success=status(result),rejected=[status(denied),status(held)])))

if __name__=="__main__":main()
