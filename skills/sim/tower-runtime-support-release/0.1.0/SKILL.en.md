# tower-runtime-support-release 0.1.0

[中文](SKILL.md)

Runtime support-gated release

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`release_on_support`) · [Evidence](evidence/validation.json)

## Inputs and units

- rt has env, motion, scene, calibration, table, snapshot/read_object, references, held, sha, execute/call; object world pose xyz(m),wxyz, held reference 4×4 link6-to-object matrix, joints rad, normalized grip [0,1].
- release_on_support(rt,object_id,support_ids,required_count=1,allow_table=False); support_ids actual scene objects, table_height from rt.table if allowed.

## Preconditions

- rt.held must equal object_id with active arms/grips. Original release_impl checks support_report before opening; table accepted only if allow_table.

## Results and exit conditions

- release_phase=True, temporarily ends hold guard; six steps linearly open each closed command to1, then three observation actions by default; support_report and stability_report after, postconditions_met requires both. finally release_phase=False, clear held/references and restore rt.guard before testing postconditions.
- Operation returns actual_state,release (support_before,support_after,stability,postconditions_met,samples), rt.call records.
- Runtime.call uses SkillCall; row includes skill/version/source_sha256/parameters, mode, status/stage/reason, actions_used/remaining_budget, actual_state, evidence, times and postconditions if present. SkillInapplicable records inapplicable, other errors execution_failed; actual native-success control exception propagates after recording.

## Failure modes

- Not holding target inapplicable, unsupported RuntimeError before opening, unstable/post-release unsupported execution_failed after possible opening/reference clear.

## Offline coverage

- Actual support_release/support/stability with stub tabletop/opening/readback:6+3=9 actions, grip1, held cleared; unsupported .1m height rejects zero actions and retains held.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual physical support, force, gripper motion and release stability.

## Strengths

- Checks support both before opening and after, with independent sampled stability.

## Limitations

- Actual S1/S2 source branches, SkillCall records (mode=offline-mock-contract) or orchestration are exercised with synthetic Runtime/certificates/actions/readback replacing native runtime and planning; completed is a mock-contract outcome.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-runtime-support-release/0.1.0/example.py
python -B -O skills/sim/tower-runtime-support-release/0.1.0/example.py
```
