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

        result=call(host,"box",arm="left",max_angle=[.1,.3])
        attempts=[row for row in host.events if row[0]=="grasp"]
        if result["arm"]!="left" or [row[3] for row in attempts]!=[.1,.3]:
            raise ValueError("Angle relaxation differs")
        host.fail_grasp=True
        try:call(host,"box",arm="right",max_angle=[.1,.2])
        except PlanningFailed as exc:
            if str(exc)!="no reachable grasp":raise
            rejected=str(exc)
        else:raise ValueError("Exhausted grasp accepted")
        print(json.dumps(dict(passed=True,arm="left",attempts_rad=[row[3] for row in attempts],rejected=rejected)))

if __name__=="__main__":main()
