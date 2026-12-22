"""Construct world TCP axes from opposing local wall normals."""
import json
import numpy as np
from skill import call

def main():
    R=np.array([[0,-1,0],[1,0,0],[0,0,1.]])
    out=call([1,0,0],[-1,0,0],[1,0,0],R)
    expected=np.column_stack(([0,0,-1],[0,1,0],[1,0,0]))
    if not np.allclose(out,expected) or not np.isclose(np.linalg.det(out),1):
        raise ValueError("Frame differs")
    rejected=[]
    for args,msg in [(([1,0,0],[1,0,0],[1,0,0],R),"normals must represent opposing wall faces"),
                     (([0,0,1],[0,0,-1],[0,0,1],R),"degenerate wall normal")]:
        try:call(*args)
        except ValueError as exc:
            if str(exc)!=msg:raise
            rejected.append(str(exc))
        else:raise ValueError("Invalid wall accepted")
    print(json.dumps(dict(passed=True,rotation=out.tolist(),determinant=float(np.linalg.det(out)),rejected=rejected)))

if __name__=="__main__":main()
