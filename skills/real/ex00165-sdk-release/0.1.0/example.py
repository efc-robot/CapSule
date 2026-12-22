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

        denied = reject(lambda: call(owner), "not an idle never-armed session")
        transport.recording = False
        transport.armed = True
        denied_armed = reject(lambda: call(owner), "not an idle never-armed session")
        transport.armed = False
        result = call(owner)
        if result != {"exiting": True} or transport.calls[-1] != dict(op="release", session=owner.session):
            raise ValueError("Unexpected synthetic release")
        print(json.dumps(dict(passed=True, released=result, rejected=[denied, denied_armed])))


if __name__ == "__main__":
    main()
