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
        rt=Runtime(p);rt.capture("block",["left_arm"])
        result=call(rt,"block",[],allow_table=True)
        if result["status"]!="completed" or not result["postconditions"]["release"]["postconditions_met"] or rt.held is not None or result["actions_used"]!=9:
            raise ValueError("Support release differs: "+str(status(result)))
        success=dict(status=result["status"],actions=result["actions_used"],grip=rt.motion.cmd["left_arm_grip"])
    with folder() as p:
        rt=Runtime(p);rt.capture("block",["left_arm"]);rt.objects["block"][2]=.1
        denied=call(rt,"block",[],allow_table=True)
        if denied["status"]!="execution_failed" or "actual support not verified" not in denied["reason"] or denied["actions_used"] or rt.held!="block":
            raise ValueError("Unsupported release accepted")
    print(json.dumps(dict(passed=True,success=success,rejected=status(denied))))

if __name__=="__main__":main()
