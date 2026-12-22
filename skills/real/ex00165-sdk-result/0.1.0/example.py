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

        key = "synthetic-stage"
        transport.results[key] = dict(outcome="pending", session=owner.session, sha256="a"*64)
        result = call(owner, key)
        if result["outcome"] != "pending" or transport.calls[-1] != dict(op="result", id=key, session=owner.session):
            raise ValueError("Unexpected synthetic result")
        rejected = reject(lambda: call(owner, "unknown-stage"), "unknown request")
        if any(row["op"] == "run" for row in transport.calls):
            raise ValueError("Result lookup submitted a command")
        print(json.dumps(dict(passed=True, result=result, rejected=rejected)))


if __name__ == "__main__":
    main()
