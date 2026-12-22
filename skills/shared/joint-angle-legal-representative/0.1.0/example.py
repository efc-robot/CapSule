"""Check equivalent rotations against three independent limit sets."""
import json
import math
import numpy as np
from skill import call


def main():
    raw = [2*math.pi+.2, -2*math.pi+.3, .1]
    current = [.15, .25, .05]
    types = ["revolute", "continuous", "prismatic"]
    urdf = [[-1,1],[-1,1],[-.2,.5]]
    hard = [[-.5,.5],[-.7,.7],[-.1,.4]]
    soft = [[-.4,.4],[-.6,.6],[0,.3]]
    value, info = call(raw,current,types,urdf,hard,soft)
    if not (np.allclose(value,[.2,.3,.1],rtol=0,atol=1e-12)
            and info["shift_turns"] == [-1,1,0]
            and np.allclose(info["legal_lower"],[-.4,-.6,0])
            and np.allclose(info["legal_upper"],[.4,.6,.3])
            and np.allclose(info["normalized_delta"],[.05,.05,.05])):
        raise ValueError("unexpected legal representative")
    rejected = []
    tests = [
        ("Empty legal interval", raw,current,types,urdf,hard,[[.6,.7],*soft[1:]]),
        ("No legal equivalent", [math.pi,*raw[1:]],current,types,urdf,hard,soft),
        ("No legal value", [*raw[:2],.6],current,types,urdf,hard,soft),
        ("Invalid joints or limits", [float("nan"),*raw[1:]],current,types,urdf,hard,soft),
        ("Joint/limit shape mismatch", raw,current[:2],types,urdf,hard,soft),
    ]
    for prefix,*args in tests:
        try:
            call(*args)
        except ValueError as exc:
            if not str(exc).startswith(prefix):
                raise RuntimeError("unexpected rejection") from exc
            rejected.append(str(exc))
        else:
            raise ValueError("invalid joint input accepted")
    print(json.dumps(dict(passed=True, result=value.round(10).tolist(), shifts=info["shift_turns"],
                          legal_lower=info["legal_lower"], legal_upper=info["legal_upper"],
                          raw_delta=np.round(info["raw_delta"],10).tolist(),
                          normalized_delta=np.round(info["normalized_delta"],10).tolist(), rejected=rejected)))


if __name__ == "__main__":
    main()
