"""Classify synthetic prefix histories using the actual convex contact LP."""
import itertools
import json
from copy import deepcopy
from skill import call

def box(half):return list(itertools.product(*[(-x,x) for x in half]))
def main():
    pose=[0.,0.,0.,1.,0.,0.,0.]
    frame=dict(tools={"left_arm":pose.copy(),"right_arm":pose.copy()},objects={"board":dict(pose=pose.copy())})
    history=[deepcopy(frame),deepcopy(frame)]
    scene={"board":dict(vertices=box((.02,.02,.02)))}
    grip=dict(parts={k:dict(hull_vertices=box((.005,.005,.005))) for k in ("link7","link8")})
    cases={}
    for key,commands,expected in [
        ("paired",{"left_arm":.5,"right_arm":.5},"paired_held_candidate"),
        ("single",{"left_arm":.5,"right_arm":1.},"single_held_candidate"),
        ("empty",{"left_arm":1.,"right_arm":1.},"empty")]:
        result=call(history,commands,scene,grip)
        if result["mode"]!=expected or result["physical_hold_verified"]:
            raise ValueError("Entry classification differs")
        cases[key]=dict(mode=result["mode"],arms_by_object=result["arms_by_object"])
    history[0]["objects"]["board"]["pose"][0]=.01
    moved=call(history,{"left_arm":.5,"right_arm":.5},scene,grip)
    if moved["mode"]!="unresolved_closed_gripper":raise ValueError("Relative drift not rejected")
    try:call([],{"left_arm":.5},scene,grip)
    except ValueError as exc:
        if str(exc)!="actual state history required":raise
        rejected=str(exc)
    else:raise ValueError("Missing history accepted")
    print(json.dumps(dict(passed=True,cases=cases,relative_drift_mode=moved["mode"],rejected=rejected,physical_hold_verified=False)))

if __name__=="__main__":main()
