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

        method = "state.get_all_joint_states"
        result = call(owner, method)
        if result["data"] != {"name": ["lift_joint"], "position": [.5]}:
            raise ValueError("Unexpected synthetic read")
        if transport.calls[-1] != dict(op="read", method=method, session=owner.session):
            raise ValueError("Read request differs")
        rejected = reject(lambda: call(owner, "robot_control.homing"), "not an installed read API")
        print(json.dumps(dict(passed=True, read=result, rejected=rejected)))


if __name__ == "__main__":
    main()
