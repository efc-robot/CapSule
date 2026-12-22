"""Exercise timing orchestration using a deterministic injected TOPP double."""
import json
import numpy as np
from skill import call


class FixturePlanner:
    joint_limits=np.array([[-1.,1.],[-1.,1.]])
    move_group_joint_indices=[0,1]

    def __init__(self, overshoot=False, fail=False):
        self.overshoot=overshoot
        self.fail=fail
        self.calls=0

    def TOPP(self,path,time_step):
        self.calls+=1
        if self.fail:
            raise RuntimeError("synthetic timing failure")
        rows=np.asarray(path,dtype=float)
        if self.overshoot and len(rows)>2:
            rows=rows.copy()
            rows[1,0]=2.
        t=np.linspace(0.,1.,len(rows))
        return t,rows,np.zeros_like(rows),np.zeros_like(rows),1.


def no_collision(rows):
    return []


def main():
    path=np.array([[0.,0.],[.5,.5],[1.,0.]])
    direct=call(FixturePlanner(),path,.1,no_collision)
    if not (direct["status"]=="Success" and direct["timing"]=="cubic"
            and direct["waypoints"]==2 and direct["duration"]==1.
            and np.allclose(direct["position"],path[[0,-1]])):
        raise ValueError("direct timed route mismatch")
    planner=FixturePlanner(overshoot=True)
    fallback=call(planner,path,.1,no_collision,simplify=lambda rows:rows)
    if not (fallback["status"]=="Success" and fallback["timing"]=="linear segments"
            and fallback["duration"]==2. and np.allclose(fallback["position"],path)
            and np.allclose(fallback["time"],[0.,1.,2.]) and planner.calls==3):
        raise ValueError("fallback did not retain checked waypoints")
    still=call(FixturePlanner(),[[.2,.3],[.2,.3]],.1,no_collision)
    if still["timing"]!="stationary" or still["duration"]!=0. or not np.allclose(still["position"],[[.2,.3]]):
        raise ValueError("stationary result mismatch")
    raw_limit=call(FixturePlanner(),[[0.,0.],[1.1,0.]],.1,no_collision)
    raw_collision=call(FixturePlanner(),path,.1,lambda rows:[("synthetic_a","synthetic_b")])
    fail=call(FixturePlanner(fail=True),path,.1,no_collision)
    if raw_limit.get("status")!="joint_limit" or raw_limit.get("stage")!="raw":
        raise ValueError("raw limit rejection missing")
    if raw_collision.get("status")!="path collision" or raw_collision.get("stage")!="raw":
        raise ValueError("raw collision rejection missing")
    if fail.get("status")!="time_parameterization":
        raise ValueError("timing failure not reported")
    print(json.dumps(dict(passed=True,direct=dict(timing=direct["timing"],duration=direct["duration"],position=direct["position"].tolist()),
                          fallback=dict(timing=fallback["timing"],duration=fallback["duration"],position=fallback["position"].tolist(),time=fallback["time"].tolist(),topp_calls=planner.calls),
                          stationary=dict(timing=still["timing"],duration=still["duration"]),
                          raw_limit=raw_limit,raw_collision=raw_collision,timing_failure=fail)))


if __name__ == "__main__":
    main()
