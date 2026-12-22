# tower-grip-aperture-check 0.1.0

[中文](SKILL.md)

Screen angular aperture readings and change since closure using provisional object-specific envelopes from the original evidence function.

Entry · `skill.py:call(g, kind, arms, close_reference=None)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/65-real/evidence.py) (`grip_check`) · [Evidence](evidence/validation.json)

## Inputs and units

- g: array-like angular aperture readings (rad), original station computes finger joint difference +.13 rad; left/right index 0/1. kind: long, short, post, cap, roof.
- arms: iterable of holding arm indices. close_reference: optional corresponding angular aperture readings at closure, same indexing and units.

## Preconditions

- long/short must select both 0 and 1, other kinds exactly one arm. Bounds inclusive: long/short .40–.66, post .24–.46, cap .31–.49, roof .28–.46 rad. Selected readings finite.
- Board aperture difference ≤.085 rad; when close_reference given, selected reference finite and max absolute drift ≤.045 rad.

## Return and postconditions

- Returns None if checks pass. Does not output physical jaw distance, load or success.

## Failure feedback

- Hold(RuntimeError): wrong number of holding arms, unexpected grip width, board aperture disagreement, grip drift since closure. Unknown kind raises KeyError; invalid indices/types may raise NumPy errors.

## Verified offline coverage

- Synthetic long board lower .40 plus .46 with close reference passes, post single arm .24 passes. Reject incorrect arm counts, outside/nonfinite readings, .10 rad board disagreement and .06 rad drift.

## Untested scope

- True object geometry, calibrated hardware grip feedback, forces/contact, payload support, intended object and real/sim grasp success.

## Strengths

- Checks object-specific provisional bounds and drift independently of robot host.

## Limitations

- Original envelopes are provisional for printed set and G fingers; no proof of holding intended object. Does not validate overall array shape or nonnegative in-range indices beyond its indexing/arm count checks.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/tower-grip-aperture-check/0.1.0/example.py
python -B -O skills/shared/tower-grip-aperture-check/0.1.0/example.py
```

This extracted pure function does not import the other archived host-dependent code. Structural validation checks the public source digest.
