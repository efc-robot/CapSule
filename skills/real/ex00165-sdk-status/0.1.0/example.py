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

        status = call(owner)
        if status["mode"] != "owner" or status["generation"] != [1, 2] or not status["motor_api"]:
            raise ValueError("Unexpected owner status")
        if transport.calls[-1] != {"op": "status"}:
            raise ValueError("Status request included foreign fields")
        transport.generation.append(3)
        rejected = reject(lambda: call(owner), "stale client")
        print(json.dumps(dict(passed=True, status=status, rejected=rejected)))


if __name__ == "__main__":
    main()
