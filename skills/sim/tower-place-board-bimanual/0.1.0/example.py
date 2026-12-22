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
    goal=[0,0,.05,1,0,0,0]
    with folder() as p:
        rt=Runtime(p);rt.scene["block"]["vertices"]=box((.05,.02,.01)).tolist()
        rt.objects["block"][2]=.01
        with planner_fixture(rt):
            result=call(rt,"block",["left_arm","right_arm"],goal,["left_support","right_support"],return_home=True)
            if result["status"]!="completed" or result["actions_used"]!=14 or rt.held is not None:
                raise ValueError("Paired board placement differs: "+str(status(result)))
            success=dict(status=result["status"],actions=result["actions_used"],final=rt.read_object("block").tolist())
            try:call(rt,"block",["left_arm","left_arm"],goal,["left_support","right_support"])
            except RuntimeError as exc:
                if str(exc)!="two distinct grippers and support objects required":raise
                rejected=str(exc)
            else:raise ValueError("Duplicate arm accepted")
    print(json.dumps(dict(passed=True,success=success,rejected=rejected)))

if __name__=="__main__":main()
