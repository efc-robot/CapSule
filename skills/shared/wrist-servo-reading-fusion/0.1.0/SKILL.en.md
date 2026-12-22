# wrist-servo-reading-fusion 0.1.0

[中文](SKILL.md)

Fuse wrist edge and projected offsets and retain disagreement for downstream decisions.

Entry · `skill.py:call(side, edges_mm, projected_mm, scale, cue, cfg)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/legacy-tower-real/tower/skills/wrist_servo.py) (`measure`) · [Evidence](evidence/validation.json)

## Inputs and units

- side: left/right. edges_mm: nonempty sequence of signed metric edge estimates (mm). projected_mm: projected offset (mm) or None. scale: pixels per mm at board top.
- cue: mapping center_px (signed center cue in pixels before side conversion), gap_px (pixels), optional angle (degrees, default 0), or None. cfg: edge_spread_mm and disagree_mm (both mm, defaults 6 and 3).

## Preconditions

- Caller supplies proper side, finite edge estimates, scale and calibrated cue with consistent wrist convention. Function explicitly tests cue/edges/projected presence and projected finiteness only.

## Return and postconditions

- Returns (Reading, None) or (None, "unclear"). Reading fields side, px (center_px for right, negated for left), dx_mm, metric_mm=mean(edges), projected_mm, scale, gap_px, angle_deg, edges_mm tuple, disagree.
- Disagree if spread ≥ edge_spread_mm or abs(projected−metric) ≥ disagree_mm. When disagree choose smaller absolute magnitude (metric on tie); otherwise average metric and projected.

## Failure feedback

- Missing/empty cue/edges or missing/nonfinite projection returns (None,"unclear"). Missing cue/cfg keys or malformed inputs can raise errors. Disagreement remains a valid conservative reading.

## Verified offline coverage

- Left edges [2,4], projected 4, cue center 10 gives metric 3, dx 3.5 mm, px −10, no disagreement. Right edges [1,9], projected 2 gives disagreement and conservative dx 2 mm.
- Empty edges, NaN projection, absent cue return unclear.

## Untested scope

- Actual image extraction, optical metric calibration, finite/positive scale validation, physical gap/contact, downstream real/sim motion outcome.

## Strengths

- Conservative fusion with explicit disagreement flag, preserves input estimates and side-sign convention.

## Limitations

- Only selected measurement fusion. Invalid side falls into non-right sign branch; edge values, cue numbers and scale are not comprehensively validated. No actuator or coordinate transformation.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/wrist-servo-reading-fusion/0.1.0/example.py
python -B -O skills/shared/wrist-servo-reading-fusion/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
