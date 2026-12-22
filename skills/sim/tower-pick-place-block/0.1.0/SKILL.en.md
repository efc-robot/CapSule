# tower-pick-place-block 0.1.0

[中文](SKILL.md)

Single-arm block acquire/carry/place

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`pick_place_block`) · [Evidence](evidence/validation.json)

## Inputs and units

- rt has env, motion, scene, calibration, table, snapshot/read_object, references, held, sha, execute/call; object world pose xyz(m),wxyz, held reference 4×4 link6-to-object matrix, joints rad, normalized grip [0,1].
- pick_place_block(rt,object_id,arm,goal,support_ids=(),allow_table=False,goal_yaw_symmetries=None,return_home=True,task_upright_yaw_free=False). Goal xyz(m),wxyz, support labels, yaw symmetries degrees, task upright free yaw.

## Preconditions

- Single arm, required_count=1; if no held ref plan_acquire/execute then capture, held checked by carry. Native shape_profile triangular extrusion (six vertices) uses .006m/2° feedback, others .012m/4°; symmetric prism parallel_prism_end_faces.

## Results and exit conditions

- Sequence acquire/capture if needed, carry_held_object protecting supports, release_on_support (one support or explicit table), withdraw_after_release protecting object/supports (all arms for home, else active arm); each child must completed. Operation returns snapshot, SkillCall parent row.
- Runtime.call uses SkillCall; row includes skill/version/source_sha256/parameters, mode, status/stage/reason, actions_used/remaining_budget, actual_state, evidence, times and postconditions if present. SkillInapplicable records inapplicable, other errors execution_failed; actual native-success control exception propagates after recording.

## Failure modes

- Any child inapplicable/failure stops subsequent stages and propagates to parent record; capture/geometry/host errors recorded.

## Offline coverage

- Synthetic acquisition/feedback with actual release predicates/withdraw orchestration, single arm table goal [.1,0,.02],13 actions completed; .01m lift fails parent after two actions.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual acquisition, IK, holding, shape policy, contact and tower task.

## Strengths

- Reuses S1 children, immutable refs and support protection, stops on child refusal.

## Limitations

- Actual S1/S2 source branches, SkillCall records (mode=offline-mock-contract) or orchestration are exercised with synthetic Runtime/certificates/actions/readback replacing native runtime and planning; completed is a mock-contract outcome.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-pick-place-block/0.1.0/example.py
python -B -O skills/sim/tower-pick-place-block/0.1.0/example.py
```
