# joint-angle-legal-representative 0.1.0

[中文](SKILL.md)

Choose legal nearest 2π-equivalent representatives independently for each rotational joint, intersecting three limit sources.

Entry · `skill.py:call(raw, current, types, urdf_limits, hard_limits, soft_limits)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/legal_joint_representative.py) (`nearest_legal`) · [Evidence](evidence/validation.json)

## Inputs and units

- raw and current: one-dimensional N joint vectors, radians for revolute/continuous, original consistent position units for non-rotational joints. types: N corresponding joint type strings.
- urdf_limits, hard_limits, soft_limits: arrays of shape (N,2), each lower/upper in the same joint order and units. Infinite bounds are supported, NaN is rejected.

## Preconditions

- Same vector shape, matching N×2 limits, finite raw/current, no NaN in limits, types length N. Intersection lo=max of three lowers, hi=min of three uppers for each joint.

## Return and postconditions

- Returns (numpy.ndarray, info dict). info fields shift_turns (integer 2π shift), legal_lower, legal_upper, raw_delta=raw−current, normalized_delta=result−current. Non-rotational types use zero shift.

## Failure feedback

- ValueError for joint/limit shape mismatch, invalid joints or limits, empty legal interval, no legal equivalent, or no legal value. Joint types beyond revolute/continuous use the unshifted branch.

## Verified offline coverage

- Mixed revolute/continuous/prismatic synthetic vectors yield [0.2,0.3,0.1], shifts [−1,+1,0], legal lower [−0.4,−0.6,0], upper [0.4,0.6,0.3], normalized delta [.05,.05,.05].
- Reject empty intersection, no equivalent, out-of-range prismatic value, nonfinite joint and shape mismatch.

## Untested scope

- URDF/runtime_limits extraction from an actual Isaac host, actual device limits, continuous unbounded edge cases, IK/collision and trajectories.

## Strengths

- Combines independent limit sources and reports the exact shifts and displacement vectors.

## Limitations

- Independent per-joint normalization only; does not verify collision or trajectory feasibility. Caller supplies correct joint types, units, array length and limits.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/joint-angle-legal-representative/0.1.0/example.py
python -B -O skills/shared/joint-angle-legal-representative/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
