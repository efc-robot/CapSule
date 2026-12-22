"""Check synthetic joint/lift readings through valid_home."""
import json
from types import SimpleNamespace
from skill import call


def main():
    def sample(angles, lift=.5):
        return SimpleNamespace(angles=angles, lift_m=lift, wall_s=100.)
    cases = dict(valid=sample([.039]*12, .501), joint_boundary=sample([.04]+[0.]*11),
                 lift_outside=sample([0.]*12,.503), wrong_count=sample([0.]*11),
                 nonfinite=sample([float("nan")]+[0.]*11))
    values = {key: call(value) for key, value in cases.items()}
    if values != dict(valid=True, joint_boundary=False, lift_outside=False, wrong_count=False, nonfinite=False):
        raise ValueError("Unexpected home predicate")
    print(json.dumps(dict(passed=True, results=values)))


if __name__ == "__main__":
    main()
