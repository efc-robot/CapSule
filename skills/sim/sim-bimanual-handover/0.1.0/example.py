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
        result=call(host,"box",to="right")
        if result["giver"]!="left" or result["arm"]!="right" or host.holding("box")!="right":
            raise ValueError("Mock handover result differs")
        if host.events[0][-1] is not True or host.events[-1][-1] is not False:
            raise ValueError("Temporary collision allowance not restored")
        host.held["right"]["riders"]=["synthetic-content"]
        try:call(host,"box",to="left")
        except ValueError as exc:
            if "loaded container handover is unsupported" not in str(exc):raise
            rejected=str(exc)
        else:raise ValueError("Loaded handover accepted")
        print(json.dumps(dict(passed=True,giver=result["giver"],arm=result["arm"],permissions_restored=True,rejected=rejected)))

if __name__=="__main__":main()
