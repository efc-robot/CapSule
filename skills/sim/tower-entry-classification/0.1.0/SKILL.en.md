# tower-entry-classification 0.1.0

[中文](SKILL.md)

Entry classification from history geometry

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/entry_state.py) (`classify_entry`) · [Evidence](evidence/validation.json)

## Inputs and units

- classify_entry(history,grip_commands,scene,gripper,contact_neighborhood=.0015,max_relative_translation=.005,max_relative_angle_deg=5.). history frames tools[arm], objects[label]['pose'] world xyz(m),wxyz; grip_commands per arm [0,1]; scene[label]['vertices'] local convex vertices(m), gripper.parts.link7/link8.hull_vertices local hand geometry(m).

## Preconditions

- Nonempty history, each grip in [0,1]; skip grip≥.7, otherwise local Y shift ±(−.01+.054×grip)m for link7/8. Caller supplies valid poses and geometry supporting convex hull.

## Results and exit conditions

- World convex-hull halfspace LP computes each finger/object margin(m)≥−contact_neighborhood; max historic inv(tool)@object translation/rotation relative to last frame within thresholds for candidate. Multiple matches ambiguous; two arms same object paired_held_candidate, one arm single, no association all open empty, else unresolved_closed_gripper.
- Returns mode,arms_by_object,ambiguous,reports (arm/object/finger_margins_m/relative_translation_m/relative_angle_deg/contact_candidate/relative_motion_consistent),physical_hold_verified=false,scope,thresholds.

## Failure modes

- Empty history/invalid grip ValueError, LP failure or degenerate hull/pose errors propagate; ambiguity/unstable returns mode.

## Offline coverage

- Synthetic symmetric hulls and two frames yield paired/single/empty; historical relative drift .01m gives unresolved_closed_gripper; missing history rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual calibration, contact force, physical lift; Runtime.adopt_entry separately requires ≥2 genuine prefix states matching live state.

## Strengths

- Requires both finger geometry neighborhoods and relative-motion consistency, never asserts physical hold.

## Limitations

- Convex near-contact is no physical force/hold evidence; function itself only requires nonempty history.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-entry-classification/0.1.0/example.py
python -B -O skills/sim/tower-entry-classification/0.1.0/example.py
```
