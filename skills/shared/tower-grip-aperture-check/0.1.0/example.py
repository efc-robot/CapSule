"""Check provisional aperture envelopes on synthetic gripper readings."""
import json
from skill import call, Hold


def main():
    if call([.4,.46],"long",[0,1],[.41,.45]) is not None:
        raise ValueError("board acceptance return mismatch")
    if call([.24,.8],"post",[0]) is not None:
        raise ValueError("single-arm boundary return mismatch")
    cases=[
        ("wrong number of holding arms",[.45,.46],"long",[0],None),
        ("wrong number of holding arms",[.45,.46],"cap",[0,1],None),
        ("unexpected grip width",[.39,.46],"long",[0,1],None),
        ("unexpected grip width",[float("nan"),.46],"long",[0,1],None),
        ("board aperture disagreement",[.4,.5],"long",[0,1],None),
        ("grip drift since closure",[.45,.46],"long",[0,1],[.39,.46]),
    ]
    rejected=[]
    for expected,g,kind,arms,ref in cases:
        try:
            call(g,kind,arms,ref)
        except Hold as exc:
            if str(exc)!=expected:
                raise RuntimeError("unexpected hold") from exc
            rejected.append(str(exc))
        else:
            raise ValueError("invalid aperture accepted")
    print(json.dumps(dict(passed=True,board_at_lower_boundary=None,single_arm_at_lower_boundary=None,rejected=rejected)))


if __name__ == "__main__":
    main()
