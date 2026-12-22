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
        region=(np.eye(4),[-.1,-.1],[.1,.1])
        result=call(host,"box",region,orientation="upright")
        if result["arm"]!="left" or result["spot"]!=[.05,.02,0.,1.] or host.held:
            raise ValueError("Mock placement differs")
        try:call(host,"box",region)
        except ValueError as exc:
            if str(exc)!="'box' is not held":raise
            rejected=str(exc)
        else:raise ValueError("Unheld placement accepted")
        print(json.dumps(dict(passed=True,arm=result["arm"],spot=result["spot"],forwarded=host.events[0],rejected=rejected)))

if __name__=="__main__":main()
