# ex001-post-home-controller-check 0.1.0

[中文](SKILL.md)

Numeric home-readback predicate

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/post_home_recovery.py) (`valid_home`) · [Evidence](evidence/validation.json)

## Inputs and units

- sample exposes angles (12 left/right arm joint angles in radians) and lift_m (lift height in metres). The archived StationarySample also carries wall_s (seconds), unused by this predicate.

## Preconditions

- Supply a length-bearing numeric angles sequence and numeric lift_m. Timestamp, controller state and joint ordering are not checked here.

## Results and exit conditions

- Returns bool: exactly 12 finite angles, each abs(q)<0.04, and abs(lift_m−0.5)<0.002. Both bounds are strict; no SDK invocation.

## Failure modes

- False for values outside the predicate; missing attributes or nonnumeric data can raise AttributeError/TypeError.

## Offline coverage

- Twelve 0.039 rad readings at lift 0.501 m pass; 0.04 rad, lift 0.503 m, 11 angles and NaN return false.

## Untested scope

- Physical homing, freshness, controller transition and restore_after_homing; hardware/simulation.

## Strengths

- Exact joint and lift thresholds independent of SDK.

## Limitations

- Numeric predicate only; safe controller transition requires the additional evidence in restore_after_homing.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex001-post-home-controller-check/0.1.0/example.py
python -B -O skills/real/ex001-post-home-controller-check/0.1.0/example.py
```
