"""Review an actual archived interpolated path with a synthetic executor."""
import json
import numpy as np
from skill import call


def main():
    start=[.1,.5,-.5,.2,0.,.1]
    targets=[[.16,.55,-.55,.22,.01,.12]]
    right=[0.]*6
    calls=[]
    def review(rows,period):
        calls.append("review")
        if not np.allclose(rows[0],start) or not np.allclose(rows[-1], targets[0]):
            raise ValueError("Endpoints differ")
        if period!=.025 or np.max(abs(np.diff(rows,axis=0)))>.00375001:
            raise ValueError("Interpolation increment")
        return True
    def execute(rows,period):
        calls.append("execute")
        return dict(samples=len(rows),period_s=period,
                    max_step_rad=round(float(np.max(abs(np.diff(rows,axis=0)))),10),
                    final=rows[-1].tolist())
    output=call(start,targets,right,review,execute)
    if calls!=["review","execute"]:
        raise ValueError("Review did not precede execution")
    rejected=[]
    for candidate, checker, reason in [(targets,lambda *_:False,"path rejected"),
                                        ([[.1,.9,-.5,.2,0.,.1]],review,"unexpected node spacing")]:
        try:
            call(start,candidate,right,checker,execute)
        except ValueError as exc:
            if str(exc)!=reason:
                raise
            rejected.append(str(exc))
        else:
            raise ValueError("Invalid path accepted")
    if calls.count("execute")!=1:
        raise ValueError("Rejected path executed")
    print(json.dumps(dict(passed=True, output=output, rejected=rejected)))


if __name__ == "__main__":
    main()
