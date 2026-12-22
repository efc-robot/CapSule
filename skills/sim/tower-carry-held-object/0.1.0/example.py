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
    goal=[.1,0,.04,1,0,0,0]
    with folder() as p:
        rt=Runtime(p);rt.capture("block",["left_arm"])
        with planner_fixture(rt):
            result=call(rt,"block",["left_arm"],goal,{"goal_yaw_symmetries":[0.,180.]})
            if result["status"]!="completed" or not np.isclose(result["postconditions"]["physical_lift_m"],.02) or result["postconditions"]["position_error_m"]!=0:
                raise ValueError("Mock carry differs: "+str(status(result)))
            success=dict(status=result["status"],actions=result["actions_used"],lift_m=round(result["postconditions"]["physical_lift_m"],8))
        rt.lift=.01
        with planner_fixture(rt):
            denied=call(rt,"block",["left_arm"],goal,{"goal_yaw_symmetries":[0.,180.]})
            if denied["status"]!="execution_failed" or "rise below existing18mm" not in denied["reason"] or denied["actions_used"]!=1:
                raise ValueError("Low lift not refused: "+str(status(denied)))
        rt.held=None
        with planner_fixture(rt):
            missing=call(rt,"block",["left_arm"],goal)
            if missing["status"]!="inapplicable" or missing["actions_used"]:
                raise ValueError("Absent held reference accepted")
        print(json.dumps(dict(passed=True,success=success,rejected=[status(denied),status(missing)])))

if __name__=="__main__":main()
