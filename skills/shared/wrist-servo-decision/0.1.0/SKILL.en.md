# wrist-servo-decision 0.1.0

[中文](SKILL.md)

Return one dual-arm wrist visual-servo/descent decision from already fused wrist readings, without executing the decision.

Entry · `skill.py:call(readings, z_mm, angles, cfg)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/legacy-tower-real/tower/skills/wrist_servo.py) (`plan`) · [Evidence](evidence/validation.json)

## Inputs and units

- readings: length-two Reading-like objects in left/right order, with px signed center offset (px), dx_mm fused transverse estimate (mm), projected_mm and edges_mm (mm), scale (px/mm), gap_px (px). z_mm: two TCP heights above table in mm; angles: two pad tilt angles in rad.
- cfg: gap_min_px=6, center_px=17, edge_off_mm=4, level_rad=.024, tilt_step_rad=.034, close_below_mm=18, work_height_mm=16.4, servo_gain=.35, servo_bound_high_mm=2, servo_bound_low_mm=1, bound_switch_mm=27, descend_max_mm=3, recover_side_mm=1.5, recover_up_mm=1.5 (source defaults).

## Preconditions

- Caller provides fresh finite readings, valid height/tilt calibration and required cfg keys. Arm order left/right, +dz up and −dz down. Signed dx/tilt use source wrist/control convention, no world-frame transform.

## Return and postconditions

- Returns Step dataclass stage, dx_mm, dz_mm, tilt_rad (two elements each), kind (optional deviation), note. Possible stages from this function: reobserve, recover, close, servo, down.
- Smallest gap ≤ gap_min triggers reobserve if both gaps small or direction unclear, else recover side/up. Centered and level with max height below close threshold gives close. Servo clips tilt and dx by height bounds and remaining projected clearance; down clips descent to work height.

## Failure feedback

- reobserve kind=unclear and recover/trim kind=gap_small are decision feedback, not exceptions. Missing cfg or malformed readings can raise KeyError/index/type errors; this entry does not fully validate inputs.

## Verified offline coverage

- Synthetic centered low height gives close; heights [20,18] yield down [−3,−1.6] mm; tilted/off-center left servo limited to dx=1 mm and tilt [.034,−.02] rad.
- One small gap with clear left direction yields recover [−1.5,0] dx, [1.5,0] dz; both small yields reobserve/unclear.

## Untested scope

- Native wrist image/edge acquisition, actual Reading-to-controller integration, closed-loop recovery/run, arm kinematics/collision/forces and real/sim grasp.

## Strengths

- Deterministic single-step decision with explicit projected clearance priority and per-arm clipped offsets.

## Limitations

- Only one decision from caller-provided readings; does not issue commands or validate calibration, physical clearances or outcomes. Duck-typed synthetic readings test the used attributes.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/wrist-servo-decision/0.1.0/example.py
python -B -O skills/shared/wrist-servo-decision/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
