"""Offline interpolation of synthetic observations in a valid reference bracket."""
import json
import math
from skill import call


def main():
    ref = dict(side="left", signature="synthetic-bracket", lo=200., hi=250., scale=1.1)
    observations = [dict(kind="long", height_mm=h, threshold_span_mm=2., p90=1.5,
                         angle_deg=3., tests=2) for h in (219., 220., 221.)]
    result = call(ref, "left", "synthetic-bracket", observations, 1., .5, .005)
    if not (math.isclose(result["change_mm"], 22.) and result["observed_range_mm"] == 2.
            and result["absolute_height_mm"] is None and result["motion_authorized"] is False):
        raise ValueError("unexpected relative height")
    boundary = call(ref, "left", "synthetic-bracket",
                    [dict(observations[0], height_mm=200.) for _ in range(3)], 0., 0., 0.)
    if boundary["change_mm"] != 0. or boundary["observed_range_mm"] != 0.:
        raise ValueError("reference lower boundary mismatch")
    failures = [
        ("stale or wrong wrist", "right", observations, 1.),
        ("changed projection geometry", "left", observations, 4.),
        ("need at least three consistent images", "left", observations[:2], 1.),
        ("unreliable outline", "left", [dict(o, p90=4.1) for o in observations], 1.),
        ("unstable measurement", "left", [dict(o, height_mm=h) for o,h in zip(observations,(210.,220.,230.))], 1.),
        ("extrapolation prohibited", "left", [dict(o, height_mm=251.) for o in observations], 1.),
    ]
    rejected = []
    for expected, side, rows, drift in failures:
        try:
            call(ref, side, "synthetic-bracket", rows, drift, .5, .005)
        except ValueError as exc:
            if str(exc) != expected:
                raise RuntimeError("unexpected rejection") from exc
            rejected.append(str(exc))
        else:
            raise ValueError("invalid observation accepted")
    print(json.dumps(dict(passed=True, relative=result, lower_boundary=boundary, rejected=rejected)))


if __name__ == "__main__":
    main()
