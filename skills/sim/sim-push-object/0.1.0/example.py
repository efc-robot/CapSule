"""Run the archived public skill against an explicit offline host substitute."""
import json
from pathlib import Path
import sys
import numpy as np
from skill import call
sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
try:
    from scripts.sim_expert_batch4_fixture import Host, PlanningFailed, imports
finally:
    sys.path.pop(0)

def main():
    host=Host()
    with imports(host):

        result=call(host,"box",direction=[1,0,0],distance=.04,arm="right")
        if result!=dict(arm="right",tilt=0.,moved=.04) or host.events[0]!=["push","box",[1,0,0],.04,"right"]:
            raise ValueError("Mock push result differs")
        host.fail_push=True
        try:call(host,"box",direction=[1,0,0],distance=.02)
        except PlanningFailed as exc:
            if str(exc)!="synthetic push refusal":raise
            rejected=str(exc)
        else:raise ValueError("Planning refusal ignored")
        print(json.dumps(dict(passed=True,result=result,rejected=rejected)))

if __name__=="__main__":main()
