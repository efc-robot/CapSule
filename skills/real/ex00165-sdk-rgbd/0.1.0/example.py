"""Exercise the public entry through the pinned archived client and an in-memory owner."""
import json
from pathlib import Path
import sys
from skill import call

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
try:
    from scripts.sdk65_offline_fixture import owner_fixture, reject
finally:
    sys.path.pop(0)


def main():
    with owner_fixture() as (owner, transport, module):

        result = call(owner)
        if set(result) != {"head", "depth", "left", "right", "skew_s"} or result["skew_s"] != 0.0:
            raise ValueError("Unexpected synthetic frame references")
        if not all(result[k]["received"] - result[k]["stamp"] < .30 for k in ("head", "depth", "left", "right")):
            raise ValueError("Invalid fixture timestamps")
        if transport.calls[-1] != dict(op="rgbd", session=owner.session):
            raise ValueError("RGB-D request differs")
        transport.force_error = "unsynchronized RGB-D"
        rejected = reject(lambda: call(owner), "unsynchronized RGB-D")
        print(json.dumps(dict(passed=True, keys=sorted(result), skew_s=result["skew_s"], rejected=rejected)))


if __name__ == "__main__":
    main()
