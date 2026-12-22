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
    goal=[.1,0,.02,1,0,0,0]
    with folder() as p:
        rt=Runtime(p)
        with planner_fixture(rt):
            result=call(rt,"block","left_arm",goal,allow_table=True,return_home=False)
            if result["status"]!="completed" or result["actions_used"]!=13 or rt.held is not None:
                raise ValueError("Pick-place differs: "+str(status(result)))
            success=dict(status=result["status"],actions=result["actions_used"],final=rt.read_object("block").tolist())
    with folder() as p:
        rt=Runtime(p);rt.lift=.01
        with planner_fixture(rt):
            denied=call(rt,"block","left_arm",goal,allow_table=True,return_home=False)
            if denied["status"]!="execution_failed" or "child skill carry_held_object" not in denied["reason"] or denied["actions_used"]!=2:
                raise ValueError("Failed carry did not stop parent")
    print(json.dumps(dict(passed=True,success=success,rejected=status(denied))))

if __name__=="__main__":main()
