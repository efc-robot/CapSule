# trajectory-rrt-parameterize 0.1.0

[中文](SKILL.md)

Coordinate time parameterization of an already planned joint path and recheck joint limits/collisions, falling back to separate segments.

Entry · `skill.py:call(planner, path, time_step, check, *, simplify=None)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/table1000-sim/planning/rrt.py) (`parameterize`) · [Evidence](evidence/validation.json)

## Inputs and units

- planner: object exposing joint_limits N×2, move_group_joint_indices and TOPP(path,time_step) returning times, positions, velocities, accelerations, duration. path: nonempty waypoint matrix in move-group order, position units as planner (radians for rotational joints).
- time_step: positive control period in planner time units (seconds in original planning context). check(rows): returns collision pairs, empty when accepted. simplify: optional callable mapping path to simplified path.

## Preconditions

- Caller supplies correctly shaped path and planner/collision checker with consistent joint order and limits. Raw path must be finite, within limits and collision free according to check. Caller-supplied simplify/check must accurately preserve/inspect geometry.

## Return and postconditions

- Success dict status=Success, time, position, velocity, acceleration arrays, duration, timing (stationary/cubic/linear segments); waypoints on nonstationary success. Limits in selected joint units, velocity and acceleration in corresponding per-time units.
- Raw bounds/collision checked first; shortcuts checked if default simplify; TOPP called; if timed samples invalid/colliding retry two-point segments, join without duplicated segment-start sample and recheck. Stationary path returns duration 0 and zero derivatives.

## Failure feedback

- Failure dict status/reason joint_limit with stage raw/timed, q and limits; path collision with stage and collisions; time_parameterization if TOPP raises RuntimeError. Malformed data or callbacks may propagate other exceptions.

## Verified offline coverage

- Injected deterministic TOPP fixture: 3 waypoints default shortcut to 2, duration 1; synthetic overshooting timing invokes 2 segment fallbacks, preserves 3 points and times [0,1,2], duration 2, 3 TOPP calls.
- Stationary duration 0; raw limit/collision and synthetic TOPP RuntimeError return declared failure statuses.

## Untested scope

- Actual MPlib TOPP timing, OMPL/RRT path search (separate plan_rrt), physical trajectory dynamics, velocity/acceleration limit validation, real collision scene and robot execution.

## Strengths

- Rechecks raw and timed samples, falls back from invalid cubic timing to piecewise path timing.

## Limitations

- This offline example tests the wrapper orchestration with a fake planner and collision callback, not the actual TOPP algorithm. Real planner/scene adapter required for actual motion. No guarantee about continuous collision or dynamics beyond supplied checker.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/trajectory-rrt-parameterize/0.1.0/example.py
python -B -O skills/shared/trajectory-rrt-parameterize/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
