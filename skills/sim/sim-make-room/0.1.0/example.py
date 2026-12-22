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

        if call(host,[np.eye(4)],arms=["right"],path=True) is not None:
            raise ValueError("Unexpected room return")
        if not np.allclose(host.position,[.1,0,0]) or host.events[0]!=["base_for",["right"],True]:
            raise ValueError("Room route differs")
        host.braced=True
        try:call(host,[np.eye(4)])
        except PlanningFailed as exc:
            if "cannot move the base while bracing" not in str(exc):raise
            rejected=str(exc)
        else:raise ValueError("Braced base moved")
        print(json.dumps(dict(passed=True,base_pose=host.position.tolist(),route=host.events,rejected=rejected)))

if __name__=="__main__":main()
