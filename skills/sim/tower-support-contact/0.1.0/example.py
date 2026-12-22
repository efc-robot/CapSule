"""Test actual support projections for two disjoint synthetic supports."""
import itertools
import json
from skill import call

def box(half):return list(itertools.product(*[(-x,x) for x in half]))
def main():
    board=[0.,0.,.05,1,0,0,0];vertices=box((.05,.02,.01))
    supports=[dict(id=side,pose=[x,0,.02,1,0,0,0],vertices=box((.02,.02,.02))) for side,x in [("left",-.025),("right",.025)]]
    good=call(board,vertices,supports,2);one=call(board,vertices,supports[:1],2)
    table=call([0,0,.01,1,0,0,0],vertices,[],1,0.)
    high=call([0,0,.06,1,0,0,0],vertices,supports,2)
    if not good["supported"] or not good["projected_center_supported"] or one["supported"] or not table["supported"] or high["supported"]:
        raise ValueError("Support geometry differs")
    try:call(board,vertices,[supports[0],supports[0]],2)
    except ValueError as exc:
        if str(exc)!="support identities must be distinct":raise
        rejected=str(exc)
    else:raise ValueError("Duplicate support accepted")
    print(json.dumps(dict(passed=True,paired=good["supported"],contact_count=sum(r["geometric_contact"] for r in good["details"]),single=one["supported"],
                          table=table["supported"],high=high["supported"],rejected=rejected)))

if __name__=="__main__":main()
