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

        receipt = dict(id="synthetic-stage", sha256="a"*64)
        result = call(owner, receipt)
        if result != dict(id=receipt["id"], accepted=True, verified=False):
            raise ValueError("Unexpected synthetic submission")
        expected = dict(op="run", id=receipt["id"], sha256=receipt["sha256"], session=owner.session)
        if transport.calls[-1] != expected:
            raise ValueError("Submission fields differ")
        # Explicit second call exercises the stub refusal; no automatic retry.
        rejected = reject(lambda: call(owner, receipt), "already submitted; query result")
        if [row for row in transport.calls if row["op"] == "run"] != [expected, expected]:
            raise ValueError("Unexpected retry")
        print(json.dumps(dict(passed=True, accepted=result, rejected=rejected)))


if __name__ == "__main__":
    main()
