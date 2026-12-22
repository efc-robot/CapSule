"""Check synthetic image/depth/encoder/timestamp evidence against supplied limits."""
import json
import numpy as np
from skill import call, Hold


def main():
    frame=np.zeros((16,16,3),np.uint8)
    frame[8:]=120
    depth=np.zeros((360,640),np.uint16)
    depth.flat[:5000]=1000
    limits=np.array([[-1.]*6,[1.]*6])
    q=np.zeros((2,6));q[0,0]=1.01
    packet=dict(head=frame,left=frame,right=frame,depth=depth,q=q,grip=[.5,.52],
                seq=2,stamp=1.,published=2.)
    previous=dict(seq=1,stamp=.9,published=1.9)
    if call(packet,previous,joint_limits=limits) is not None:
        raise ValueError("unexpected return from valid packet")
    less=depth.copy();less.flat[4999]=0
    outside=q.copy();outside[0,0]=1.011
    cases=[
        ("invalid camera right",dict(packet,right=np.zeros_like(frame))),
        ("insufficient head depth",dict(packet,depth=less)),
        ("invalid encoders",dict(packet,grip=[float("nan"),.5])),
        ("joint reading outside calibration",dict(packet,q=outside)),
        ("stale sensor packet",dict(packet,seq=1)),
        ("stale sensor packet",dict(packet,stamp=.9)),
        ("stale sensor packet",dict(packet,published=1.9)),
    ]
    rejected=[]
    for expected,bad in cases:
        try:
            call(bad,previous,joint_limits=limits)
        except Hold as exc:
            if str(exc)!=expected:
                raise RuntimeError("unexpected hold") from exc
            rejected.append(str(exc))
        else:
            raise ValueError("invalid packet accepted")
    try:
        call(packet,joint_limits=np.zeros((2,6)))
    except ValueError as exc:
        if str(exc)!="Invalid calibrated joint limits":
            raise
        bad_limits=str(exc)
    else:
        raise ValueError("invalid limits accepted")
    print(json.dumps(dict(passed=True,accepted=None,nonzero_depth=int(np.count_nonzero(depth)),
                          joint_boundary_rad=q[0,0],rejected=rejected,bad_limits=bad_limits)))


if __name__ == "__main__":
    main()
