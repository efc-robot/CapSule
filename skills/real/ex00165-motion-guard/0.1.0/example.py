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

        positions = [0.] * 14 + [.5, 0., 0.]
        command = dict(kind="lift", meters=.5)

        def review(plan):
            return dict(plan_sha256=module.digest(plan), wall=100.,
                        checks={key: True for key in sorted(module.REQUIRED | {"empty_jaws"})},
                        geometry={"fixture": True}, health={"fixture": True},
                        clearance={"fixture": True}, controller={"fixture": True})
        denied = reject(lambda: call(owner, dict(kind="lift", meters=.79),
                                      source_positions=positions, review=review), "invalid lift height")
        incomplete = reject(lambda: call(owner, command, source_positions=positions,
                                           review=lambda plan: dict(review(plan), checks={})), "review incomplete")
        if transport.files:
            raise ValueError("Rejected review wrote an artifact")
        receipt = call(owner, command, source_positions=positions, review=review)
        if (receipt["expires"] != 115. or receipt["kind"] != "lift"
                or set(key[0] for key in transport.files) != {"plans", "reviews", "evidence"}
                or transport.calls[-1]["op"] != "preflight"
                or any(row["op"] == "run" for row in transport.calls)):
            raise ValueError("Review receipt or artifact mismatch")
        transport.locked = True
        locked = reject(lambda: call(owner, command, source_positions=positions, review=review),
                        "recording or health")
        print(json.dumps(dict(passed=True, receipt=receipt, artifact_count=len(transport.files),
                              rejected=[denied, incomplete, locked])))


if __name__ == "__main__":
    main()
