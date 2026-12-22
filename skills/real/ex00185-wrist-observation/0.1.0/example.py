"""Intersect calibrated synthetic optical rays with a plane in the base frame."""
import json
import numpy as np
from skill import call


def main():
    K=np.array([[100.,0.,50.],[0.,100.,40.],[0.,0.,1.]])
    D=np.zeros(5)
    cam=np.eye(4)
    pixels=np.array([[50.,40.],[60.,20.]])
    cf=np.array([0.,0.,.5])
    result=call(cam,pixels,.5,K=K,D=D,cf=cf)
    if not np.allclose(result,[[0.,0.,.5],[.05,-.1,.5]]):
        raise ValueError("Ray-plane intersections differ")
    cam[:3,:3]=[[0.,0.,1.],[0.,1.,0.],[-1.,0.,0.]]
    try:
        call(cam,pixels[:1],.5,K=K,D=D,cf=cf)
    except ValueError as exc:
        if str(exc)!="Ray is parallel to the work surface":
            raise
        rejected=str(exc)
    else:
        raise ValueError("Parallel ray accepted")
    print(json.dumps(dict(passed=True, points_m=np.round(result,8).tolist(), rejected=rejected)))


if __name__ == "__main__":
    main()
