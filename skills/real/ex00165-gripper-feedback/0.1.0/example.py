"""Exercise the original paired feedback loop with ideal synthetic readback and a fake clock."""
import json
from unittest.mock import patch
import numpy as np
from skill import call


def main():
    base = np.eye(4)
    chain = dict(base=base, fixed=np.repeat(np.eye(4)[None],6,axis=0),
                 axes=np.tile([0.,0.,1.],(6,1)),tcp=np.array([.5,0.,0.]))
    other = dict(chain,base=base.copy())
    other["base"][1,3] = .3
    start = np.tile([0., .5, -.5, 0., 0., 0.], (2,1))
    target = start.copy()
    target[:,0] = .02
    req = dict(path=np.stack([start,target]), chains=[chain,other], speed_mps=.05, grip=[.4,.6])
    def scenario(grips):
        actual = start.copy()
        ticks = [0.]
        sent, records = [], []
        def current():
            return actual.copy(), grips, ticks[0]
        def send(command):
            actual[:] = command
            sent.append(command.copy())
        def stamp(event, **fields):
            records.append((event, fields))
        def require(condition, reason):
            if not condition:
                raise ValueError(reason)
        def sleep(seconds):
            ticks[0] += seconds
        with patch("time.monotonic", lambda: ticks[0]), patch("time.sleep", sleep):
            try:
                result = call(req, current, send, stamp, require)
            except ValueError as exc:
                if grips != [.3,.5] or str(exc)!="hold changed" or sent:
                    raise
                return str(exc), len(sent)
        endpoints = [fields for event,fields in records if event=="paired_endpoint"]
        if result is not None or len(endpoints)!=1 or not sent or np.max(abs(actual-target))>.001:
            raise ValueError("Paired feedback endpoint differs")
        if max(np.linalg.norm(row["relative_error"]) for _,row in records) > 1e-8:
            raise ValueError("Synthetic relative pose changed")
        return dict(commands=len(sent), endpoint=np.round(actual,6).tolist(), relative_error=np.round(endpoints[0]["relative_error"],8).tolist())
    success=scenario([.5,.5])
    denied, count=scenario([.3,.5])
    print(json.dumps(dict(passed=True, success=success, rejected=denied, rejected_commands=count)))


if __name__ == "__main__":
    main()
