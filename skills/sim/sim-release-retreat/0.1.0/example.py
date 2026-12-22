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

        host.held["left"]=host.held_record(host.target("box"))
        if call(host,"left") is not None or host.held or ["detach","left","box:body"] not in host.events:
            raise ValueError("Release did not detach")
        if ["screw",[-.05,0.,0.],{"lift":False}] not in host.events:
            raise ValueError("Retreat target differs")
        if host.events[-1]!=["finger_allow","left",["box:body","support"],False]:
            raise ValueError("Finger permissions not ended")
        host.held["left"]=host.held_record(host.target("box"));host.fail_withdraw=True
        try:call(host,"left")
        except PlanningFailed as exc:
            if str(exc)!="synthetic retreat refusal" or host.events[-1][-1] is not False:raise
            rejected=str(exc)
        else:raise ValueError("Retreat refusal ignored")
        print(json.dumps(dict(passed=True,detached=True,retreat_m=.05,permissions_restored=True,rejected=rejected)))

if __name__=="__main__":main()
