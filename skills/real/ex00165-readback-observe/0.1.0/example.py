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
        if len(result["positions"]) != 15 or result["positions"]["lift_joint"] != .5 or result["source_timestamp_verified"] is not False:
            raise ValueError("Unexpected synthetic readback")
        if transport.calls[-1] != dict(op="observe", session=owner.session):
            raise ValueError("Observe request differs")
        transport.force_error = "invalid feedback"
        rejected = reject(lambda: call(owner), "invalid feedback")
        print(json.dumps(dict(passed=True, observed=result, rejected=rejected)))


if __name__ == "__main__":
    main()
