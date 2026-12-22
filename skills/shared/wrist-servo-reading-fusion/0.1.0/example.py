"""Fuse consistent and disagreeing synthetic wrist observations."""
import json
import math
from dataclasses import asdict
from skill import call


def main():
    cfg=dict(edge_spread_mm=6.,disagree_mm=3.)
    cue=dict(center_px=10.,gap_px=8.,angle=5.)
    fused,error=call("left",[2.,4.],4.,2.,cue,cfg)
    if not (error is None and fused.side=="left" and fused.px==-10. and fused.dx_mm==3.5
            and fused.metric_mm==3. and fused.projected_mm==4. and fused.scale==2.
            and fused.gap_px==8. and fused.angle_deg==5. and not fused.disagree):
        raise ValueError("consistent observation mismatch")
    conservative,error=call("right",[1.,9.],2.,2.,cue,cfg)
    if not (error is None and conservative.px==10. and conservative.disagree and conservative.dx_mm==2.):
        raise ValueError("conservative disagreement mismatch")
    unclear=[]
    for edges,projection,observation in [([],4.,cue),([2.,4.],float("nan"),cue),([2.,4.],4.,None)]:
        reading,error=call("right",edges,projection,2.,observation,cfg)
        if reading is not None or error!="unclear":
            raise ValueError("invalid reading unexpectedly fused")
        unclear.append(error)
    print(json.dumps(dict(passed=True,consistent=asdict(fused),disagreement=asdict(conservative),unclear=unclear)))


if __name__ == "__main__":
    main()
