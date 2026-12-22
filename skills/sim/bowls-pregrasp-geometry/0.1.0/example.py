"""Analytic pregrasp for synthetic source boxes and three bowl poses."""
import json
import numpy as np
from skill import call

def main():
    grasp=np.eye(4)
    grasp[:3,:3]=[[0,0,1],[0,1,0],[-1,0,0]]
    grasp[:3,3]=[0,0,.2]
    bowls={f"bowl{i}":np.eye(4) for i in range(3)}
    for i,pose in enumerate(bowls.values()):
        pose[:3,3]=[i*.3,0,.2]
    bbox=[[-.03]*3,[.03]*3]
    table=dict(default_ori=[1,0,0,0],default_pos=[0,0,-.05],scale=[1,1,.1])
    hand=dict(q_range_m=[0.,.044],links=[dict(link=f"link{i}",local_bbox_m=[[-.01]*3,[.01]*3],
               origin_in_link6_m=[0,0,0],q_axis_in_link6=[0,0,0],
               installation_rotation_rpy_in_link6=[0.,0.,0.]) for i in (6,7,8)])
    result,audit=call(grasp,bowls,bbox,table,hand)
    if (not np.allclose(result[:3,3],[0,0,.26],atol=2e-9)
            or not np.allclose(result[:3,:3],grasp[:3,:3])
            or not np.isclose(audit["distance_m"],.060000001)
            or audit["physical_safety_proven"] or len(audit["endpoint_separations"])!=12
            or not all(r["separated"] for r in audit["endpoint_separations"])):
        raise ValueError("Pregrasp geometry differs")
    hand["links"][0]["q_axis_in_link6"]=[1,0,0]
    _, extended=call(grasp,bowls,bbox,table,hand)
    if not np.isclose(extended["distance_m"],.104000001):
        raise ValueError("Full jaw excursion not included in retreat")
    rejected=[]
    for args,reason in [
        ((np.eye(4),bowls,bbox,table,hand),"approach_does_not_retreat_upward"),
        ((grasp,{"bowl0":grasp},bbox,table,hand),"three_current_bowl_poses_required")]:
        try: call(*args)
        except ValueError as exc:
            if str(exc)!=reason: raise
            rejected.append(str(exc))
        else: raise ValueError("Invalid geometry accepted")
    print(json.dumps(dict(passed=True,pose=np.round(result,9).tolist(),distance_m=round(audit["distance_m"],9),
                          separated=len(audit["endpoint_separations"]),jaw_excursion_distance_m=round(extended["distance_m"],9),physical_safety_proven=False,rejected=rejected)))

if __name__=="__main__":main()
