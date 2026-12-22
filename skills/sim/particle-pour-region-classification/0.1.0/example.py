"""Classify synthetic points using the archived bottle and bowl envelopes."""
import json
import numpy as np
from skill import call


def main():
    pose=np.eye(4)
    pose[:3,3]=[.204,.7,.7423]
    particles=np.array([[.204,.7,.7623],[.244,.7,.7943],[.3,.7,.7923],
                        [.204,.7,.7423],[.204,.7,.8523]])
    bottle,bowl=call(particles,pose)
    if bottle.tolist()!=[True,False,False,False,False] or bowl.tolist()!=[False,True,False,False,False]:
        raise ValueError("Region masks differ")
    if np.any(bottle & bowl):
        raise ValueError("Overlapping masks")
    empty=call(np.empty((0,3)),pose)
    if any(row.shape!=(0,) for row in empty):
        raise ValueError("Empty mask shapes differ")
    print(json.dumps(dict(passed=True, bottle=bottle.tolist(), bowl=bowl.tolist(), empty=[x.tolist() for x in empty])))


if __name__ == "__main__":
    main()
