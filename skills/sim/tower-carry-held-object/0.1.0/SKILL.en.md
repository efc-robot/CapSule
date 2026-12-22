# tower-carry-held-object 0.1.0

[中文](SKILL.md)

Carry with immutable held reference

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`carry_held_object`) · [Evidence](evidence/validation.json)

## Inputs and units

- rt has env, motion, scene, calibration, table, snapshot/read_object, references, held, sha, execute/call; object world pose xyz(m),wxyz, held reference 4×4 link6-to-object matrix, joints rad, normalized grip [0,1].
- carry_held_object(rt,object_id,arms,goal,carry_options=None); goal world xyz(m),wxyz; options protect, goal_yaw_symmetries(degrees), feedback_transport_single/observed_object_feedback, feedback_translation_step_m/feedback_rotation_step_deg etc passed to planning/feedback.

## Preconditions

- held must come from actual entry classification/capture with object and arms matching immutable references; record protected supports, no recapture. Native Runtime.guard protects supports≤.002m/2° and held ref≤.012m/12°.

## Results and exit conditions

- plan_carry or plan_observed_transport path split through physical_hold_lift, recompute path digest execute; measured rise≥.018m before continuation. Fresh snapshot feedback/symmetric or rigid move plan (ordinary high≥goal_z+.06m, paired descent .0015m/3°, single .004m/4°). Final pose error≤.015m/15°, guard then clear protection.
- Operation returns actual_state,physical_lift_m,position_error_m,angle_error_deg; rt.call returns record.
- Runtime.call uses SkillCall; row includes skill/version/source_sha256/parameters, mode, status/stage/reason, actions_used/remaining_budget, actual_state, evidence, times and postconditions if present. SkillInapplicable records inapplicable, other errors execution_failed; actual native-success control exception propagates after recording.

## Failure modes

- Missing held/mismatched ref inapplicable; insufficient lift/destination/guard or planner/certificate execution error execution_failed.

## Offline coverage

- Stub certificates and synthetic .02m lift then goal, two actions completed; .01m lift fails after one action, no held zero-action inapplicable.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual preflight geometry, feedback, symmetry target, immutable reference and physical carry.

## Strengths

- Checks actual lift before replanning, preserves immutable reference.

## Limitations

- Actual S1/S2 source branches, SkillCall records (mode=offline-mock-contract) or orchestration are exercised with synthetic Runtime/certificates/actions/readback replacing native runtime and planning; completed is a mock-contract outcome.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-carry-held-object/0.1.0/example.py
python -B -O skills/sim/tower-carry-held-object/0.1.0/example.py
```
