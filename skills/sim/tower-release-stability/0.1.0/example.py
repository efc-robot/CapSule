"""Evaluate three sample pose stability and short/unstable records."""
import json
from skill import call

def main():
    p=[0.,0.,.1,1.,0.,0.,0.]
    samples=[p,[.001,0,.1,1,0,0,0],[.002,0,.1,1,0,0,0]]
    good=call(samples);bad=call([p,p,[.003,0,.1,1,0,0,0]]);short=call([p,p])
    if not good["stable"] or good["position_change_m"]!=.002 or bad["stable"] or short["stable"]:
        raise ValueError("Stability predicate differs")
    print(json.dumps(dict(passed=True,stable=good,unstable=bad,short=short)))

if __name__=="__main__":main()
