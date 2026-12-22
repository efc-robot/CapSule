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

        if call(host,"drawer","slider",.05) is not None or not np.isclose(host.opening,.05):
            raise ValueError("Mock opening differs")
        if call(host,"drawer","slider") is not None or host.opening!=0:
            raise ValueError("Mock closing differs")
        pulls=[row for row in host.events if row[0]=="drawer_move"]
        pushes=[row for row in host.events if row[0]=="push"]
        if len(pulls)!=1 or pulls[0][2]!=[.05,0.,0.] or not np.isclose(pushes[0][3],.053):
            raise ValueError("Slider command differs")
        host.held["left"]=host.held_record(host.target("box"))
        try:call(host,"drawer","slider",.03)
        except ValueError as exc:
            if "both hands empty" not in str(exc):raise
            rejected=str(exc)
        else:raise ValueError("Occupied arm accepted")
        print(json.dumps(dict(passed=True,pull_m=.05,push_m=.053,closed=host.opening,rejected=rejected)))

if __name__=="__main__":main()
