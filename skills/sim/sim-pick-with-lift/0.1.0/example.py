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

        result=call(host,"box",arm="left",height=.06,base=False)
        if result["arm"]!="left" or result["rise"]!=.06 or ["lift",.06] not in host.events:
            raise ValueError("Mock lift differs")
        host.thin=True
        try:call(host,"box",arm="right",point=[0,0,0])
        except ValueError as exc:
            if "thin-object pick route does not support" not in str(exc):raise
            rejected=str(exc)
        else:raise ValueError("Incompatible thin pick accepted")
        print(json.dumps(dict(passed=True,arm=result["arm"],rise_m=result["rise"],rejected=rejected)))

if __name__=="__main__":main()
