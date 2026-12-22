"""Exercise actual public wrapper and selected archived methods with a fake host."""
import json
from pathlib import Path
import sys
from skill import call
sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
try:
    from scripts.sim_expert_offline_fixture import Host, PlanningFailed, expert_imports
finally:
    sys.path.pop(0)

def main():
    host=Host()
    with expert_imports():

        moved=call(host,"left",x=.04,z=-.02,least=.5)
        if moved!=.75 or host.straight_calls!=[dict(arm="left",displacement=[.04,0.,-.02],least=.5)] or host.solver("left").constraint_arrival!="saved":
            raise ValueError("Displacement or fraction differs")
        host.refuse_straight=True
        try:call(host,"left",y=.02)
        except PlanningFailed as exc:
            if host.solver("left").constraint_arrival!="saved":raise ValueError("Constraint not restored")
            rejected=str(exc)
        else:raise ValueError("Planner refusal ignored")
        print(json.dumps(dict(passed=True,fraction=moved,requested=host.straight_calls[0],rejected=rejected,constraint_restored=True)))

if __name__=="__main__":main()
