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

        result=call(host,"box",arm="left")
        if result["overhang_m"]!=.02 or len(result["segments"])!=2:
            raise ValueError("Measured reobserve loop differs")
        host.segments=0;host.fail_slide=True
        try:call(host,"box",arm="left")
        except PlanningFailed as exc:
            if str(exc)!="insufficient thin object overhang" or host.segments!=7:raise
            rejected=str(exc)
        else:raise ValueError("Unresolved overhang accepted")
        print(json.dumps(dict(passed=True,overhang_m=result["overhang_m"],segments=len(result["segments"]),failed_segments=host.segments,rejected=rejected)))

if __name__=="__main__":main()
