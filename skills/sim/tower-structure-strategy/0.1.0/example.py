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
    plan=[dict(object="preserved",preserve=True,arms=["left_arm"],goal=[0,0,.02,1,0,0,0],supports=[],role="base_support"),
          dict(object="block",preserve=False,arms=["left_arm"],goal=[0,0,.02,1,0,0,0],supports=[],role="base_support"),
          dict(object="board",preserve=False,arms=["left_arm","right_arm"],goal=[0,0,.05,1,0,0,0],supports=["preserved","block"],role="base_bridge")]
    with folder() as p:
        rt=Runtime(p);rt.env.step_lim=4
        with strategy_fixture(rt,plan) as calls:
            result=call(rt.env,None,{},p)
            if len(calls)!=2 or calls[0]["yaw"]!=[0.,90.,-90.,180.] or not calls[0]["allow_table"] or result["native_success"] or rt.env.take_action_cnt[0]!=4:
                raise ValueError("Tower dispatch differs")
            progress=json.loads((p/"tower_plan_progress.json").read_text())
            if progress["whole_tower_complete"] or progress["next_index"]!=3:
                raise ValueError("Progress claim differs")
            success=dict(calls=calls,observations=4,native_success=result["native_success"])
    with folder() as p:
        rt=Runtime(p)
        with strategy_fixture(rt,plan,fail_index=1) as calls:
            result=call(rt.env,None,{},p)
            if result["status"]!="S1_stopped" or len(calls)!=1 or rt.env.take_action_cnt[0]!=0:
                raise ValueError("Refused child did not stop structure")
            denied=result["status"]
    print(json.dumps(dict(passed=True,success=success,rejected=denied)))

if __name__=="__main__":main()
