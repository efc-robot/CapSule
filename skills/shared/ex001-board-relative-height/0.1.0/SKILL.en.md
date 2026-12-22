# ex001-board-relative-height 0.1.0

[中文](SKILL.md)

Interpolate a relative board-plane height inside a previously measured stationary wrist reference. The computation is validation-only.

Entry · `skill.py:call(ref, side, signature, measurements, drift_mm, rotation_deg, opening_change_rad)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/65-real/boardheight.py) (`relative_height`) · [Evidence](evidence/validation.json)

## Inputs and units

- ref: mapping side, signature, lo, hi, scale. lo/hi are measured optical heights in mm; scale is observed TCP change in mm divided by hi−lo, from motion_reference.
- side: left or right, signature: reference identifier matching the reference; measurements: at least three stationary-pose mappings with kind=long, height_mm, threshold_span_mm, p90 (image residual in pixels), angle_deg and tests (threshold-support count).
- drift_mm (mm), rotation_deg (degrees), opening_change_rad (radians) quantify change from the reference projection geometry.

## Preconditions

- Caller supplies a motion_reference-compatible bracket: 150 < lo < hi < 340 mm, 35 ≤ hi−lo ≤ 80 mm, 0.80 < scale < 1.2; side and signature must match. relative_height does not independently revalidate bracket construction.
- 0 ≤ drift_mm < 4, 0 ≤ rotation_deg < 2, 0 ≤ opening_change_rad < 0.015; each long-board measurement has 0 ≤ threshold_span_mm ≤ 12, 0 ≤ p90 ≤ 4, 0 ≤ angle_deg ≤ 10, tests ≥ 2; heights finite, spread ≤ 7 mm and median within inclusive bracket.

## Return and postconditions

- Returns dict change_mm=(median−lo)*scale, observed_range_mm=max−min, absolute_height_mm=None, motion_authorized=False. Heights are in the reference optical/TCP-relative convention, not absolute base-frame height.

## Failure feedback

- ValueError: stale or wrong wrist, changed projection geometry, need at least three consistent images, unreliable outline, unstable measurement, extrapolation prohibited. Missing mapping keys can raise KeyError.

## Verified offline coverage

- Synthetic bracket 200–250 mm, scale 1.1, heights 219/220/221 gives change 22 mm, range 2 mm; inclusive lower boundary gives zero change.
- Reject wrong side, drift=4 mm, two observations, p90=4.1, spread 20 mm, median 251 mm outside bracket.

## Untested scope

- Real image outline/PnP, reference calibration and physical TCP accuracy, absolute height, grip clearance, real/sim motion or task success.

## Strengths

- Explicit reference identity, geometry and reliability gates; never returns motion authorization.

## Limitations

- Only long-board measurements from one stationary pose; cannot extrapolate or infer clearance. Imports OpenCV/SciPy for the archived module although the selected function uses NumPy.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/ex001-board-relative-height/0.1.0/example.py
python -B -O skills/shared/ex001-board-relative-height/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
