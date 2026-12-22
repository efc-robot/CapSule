# tower-withdraw-after-release 0.1.0

[中文](SKILL.md)

Protected withdrawal after release

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`withdraw_after_release`) · [Evidence](evidence/validation.json)

## Inputs and units

- rt has env, motion, scene, calibration, table, snapshot/read_object, references, held, sha, execute/call; object world pose xyz(m),wxyz, held reference 4×4 link6-to-object matrix, joints rad, normalized grip [0,1].
- withdraw_after_release(rt,arms,protect=(),return_home=True): arm labels, protected structure labels, rt.home world tool ready poses, return_home selects park vs staging.

## Preconditions

- rt.held is None; read protected initial world pose.

## Results and exit conditions

- If return_home, plan_clear(...return_home=False) then execute, replan home from measured state; otherwise one staging. Every stage protected drift≤.002m/2°, return actual_state,protected_structure stable/position_change_m/angle_change_deg/scope per object (before/after drift, not three samples).
- Runtime.call uses SkillCall; row includes skill/version/source_sha256/parameters, mode, status/stage/reason, actions_used/remaining_budget, actual_state, evidence, times and postconditions if present. SkillInapplicable records inapplicable, other errors execution_failed; actual native-success control exception propagates after recording.

## Failure modes

- Active held ref inapplicable; protected drift/execution failure execution_failed.

## Offline coverage

- Stub two-stage withdrawal two actions stable; synthetic protected .003m drift fails after one; active held zero-action refusal.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual safe withdrawal, pose replanning and structure perturbation.

## Strengths

- Separate staging before measured replan home, protected-structure thresholds.

## Limitations

- Actual S1/S2 source branches, SkillCall records (mode=offline-mock-contract) or orchestration are exercised with synthetic Runtime/certificates/actions/readback replacing native runtime and planning; completed is a mock-contract outcome.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-withdraw-after-release/0.1.0/example.py
python -B -O skills/sim/tower-withdraw-after-release/0.1.0/example.py
```
