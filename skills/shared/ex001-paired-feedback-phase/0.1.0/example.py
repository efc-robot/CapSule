"""Exercise phase advancement and hold cases without a robot."""
import json
import math
from skill import call


def main():
    cases = {
        "tracking_hold": ((.2, .6, .09, .1, .008), .2),
        "candidate_reached": ((.2, .6, .09, .1, .007), .6),
        "bounded_bisection": ((0., 1., .041, .1, 0.), .5),
        "negative_progress_hold": ((.4, .8, -.03, .1, 0.), .4),
    }
    results = {}
    for label, (inputs, expected) in cases.items():
        value = call(*inputs)
        if not math.isclose(value, expected, abs_tol=1./16384, rel_tol=0.):
            raise ValueError(f"{label}: unexpected phase {value}")
        if not inputs[0] <= value <= inputs[1]:
            raise ValueError("phase outside proposed interval")
        results[label] = round(value, 8)
    print(json.dumps(dict(passed=True, phases=results)))


if __name__ == "__main__":
    main()
