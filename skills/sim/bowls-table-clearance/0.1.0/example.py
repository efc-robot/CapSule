"""Check signed vertex clearance with nonzero environment origin."""
import json
import numpy as np
from skill import call

def main():
    vertices=[[-.1,0,-.02],[.1,0,.03]]
    T=np.eye(4);T[:3,3]=[.1,.2,.3]
    a=call(vertices,T,[1,2,.5],.77)
    b=call(vertices,T,[1,2,.5],.79)
    if (not np.isclose(a["signed_source_clearance_m"],.01) or not np.isclose(b["signed_source_clearance_m"],-.01)
            or a["support_cached_vertex_index"]!=0 or not np.allclose(a["support_world_point_m"],[1.,2.2,.78])
            or not a["not_cooked_or_skin_clearance"]):
        raise ValueError("Clearance or frame differs")
    try:call(vertices,T,[0,0],.77)
    except ValueError as exc:
        if str(exc)!="invalid_live_pose_frame":raise
        rejected=str(exc)
    else:raise ValueError("Malformed origin accepted")
    print(json.dumps(dict(passed=True,above=round(a["signed_source_clearance_m"],8),
                          below=round(b["signed_source_clearance_m"],8),
                          support=np.round(a["support_world_point_m"],8).tolist(),rejected=rejected)))

if __name__=="__main__":main()
