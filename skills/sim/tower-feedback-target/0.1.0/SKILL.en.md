# tower-feedback-target 0.1.0

[中文](SKILL.md)

Short target respecting object/tool motion bounds

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/feedback_target.py) (`bounded_target`) · [Evidence](evidence/validation.json)

## Inputs and units

- bounded_target(actual,goal,tools,references,spacing,degrees): actual/goal world object 4×4, tools[arm] world xyz(m),wxyz, references[arm] link6→object 4×4; spacing m,degrees degrees.

## Preconditions

- Valid finite rigid poses, invertible references, matching tools, positive spacing/degrees; original does not comprehensively validate.

## Results and exit conditions

- nominal=min(1,spacing/max(distance,1e-12),deg2rad(degrees)/max(angle,1e-12)); linear translation/SLERP, tool end target@inv(ref); ratio maximum of object/tool translation and rotation divided by limits. If nominal ratio>1+1e-12 and start within limit, 26 bisections select feasible smaller fraction tool_limited_short_target; if start already exceeds, retain nominal existing_subdivision_for_pair_recovery; else full_short_target.
- Returns (target 4×4,dict mode,nominal_fraction,selected_fraction,maximum_motion_limit_ratio,translation_limit_m,rotation_limit_deg).

## Failure modes

- Malformed/singular matrix or invalid rotation may raise NumPy/SciPy errors; recovery mode delegates to existing downstream subdivision, ratio>1 is not bounded acceptance.

## Offline coverage

- Synthetic .2m translation with .1m limit yields fraction .5; 90° turn with1m tool offset gives .06368853, ratio .99999998; initial tool offset over limit yields recovery.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual pose feedback, replanning and paired execution.

## Strengths

- Each holding tool's bounds and object step jointly limit target.

## Limitations

- Target interpolation only, no IK/collision guarantee; recovery needs existing subdivision.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-feedback-target/0.1.0/example.py
python -B -O skills/sim/tower-feedback-target/0.1.0/example.py
```
