"""Bound object motion and hand motion in synthetic rigid geometry."""
import json
import numpy as np
from scipy.spatial.transform import Rotation
from skill import call

def main():
    actual=np.eye(4);goal=np.eye(4);goal[0,3]=.2
    p,report=call(actual,goal,{}, {},.1,90.)
    if not np.isclose(p[0,3],.1) or report["mode"]!="full_short_target":
        raise ValueError("Nominal fraction differs")
    goal=np.eye(4);goal[:3,:3]=Rotation.from_euler("z",90,degrees=True).as_matrix()
    reference=np.eye(4);reference[0,3]=-1.
    _,limited=call(actual,goal,{"left":[1.,0.,0.,1.,0.,0.,0.]},{"left":reference},.1,90.)
    if limited["mode"]!="tool_limited_short_target" or not 0<limited["selected_fraction"]<.1 or limited["maximum_motion_limit_ratio"]>1.+1e-10:
        raise ValueError("Tool motion limit differs")
    _,recovery=call(actual,goal,{"left":[2.,0.,0.,1.,0.,0.,0.]},{"left":reference},.1,90.)
    if recovery["mode"]!="existing_subdivision_for_pair_recovery" or recovery["selected_fraction"]!=1.:
        raise ValueError("Pair recovery branch differs")
    print(json.dumps(dict(passed=True,nominal=report["selected_fraction"],limited=round(limited["selected_fraction"],8),
                          ratio=round(limited["maximum_motion_limit_ratio"],8),recovery=recovery["mode"])))

if __name__=="__main__":main()
