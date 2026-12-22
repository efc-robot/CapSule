"""Compute a source-geometry target for fourteen synthetic hand members."""
import json
import numpy as np
from skill import call

def main():
    labels=[f"mahjong{g}_{i}" for g in range(4) for i in range(3)]+["mahjong4_0","mahjong4_1"]
    q=[2**-.5,2**-.5,0,0]
    objects={label:dict(pose=[i*.04,-.12,.8,*q]) for i,label in enumerate(labels)}
    bounds={label:dict(min=[-.01,-.02,-.01],max=[.01,.02,.01]) for label in [*labels,"mahjong9_0"]}
    result=call(objects,bounds)
    if (result["rightmost_label"]!="mahjong4_1" or not np.allclose(result["goal_pose"][:3],[.548,-.12,.8])
            or not np.isclose(result["computed_gap_m"],.008) or result["acceptance_gate_added"]
            or not result["upright_peer_available"] or result["official_final_xy_diagnostic"]["changes_computed_goal"]):
        raise ValueError("Target differs")
    try:call(objects,bounds,-.001)
    except ValueError as exc:
        if str(exc)!="invalid placement spacing":raise
        rejected=str(exc)
    else:raise ValueError("Negative spacing accepted")
    print(json.dumps(dict(passed=True,goal=np.round(result["goal_pose"],9).tolist(),rightmost=result["rightmost_label"],
                          gap_m=round(result["computed_gap_m"],9),outside_native=result["official_final_xy_diagnostic"]["outside_threshold"],rejected=rejected)))

if __name__=="__main__":main()
