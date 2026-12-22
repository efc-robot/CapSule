# tower-place-board-bimanual 0.1.0

[中文](SKILL.md)

Bimanual board placement with two supports

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`place_board_bimanual`) · [Evidence](evidence/validation.json)

## Inputs and units

- rt has env, motion, scene, calibration, table, snapshot/read_object, references, held, sha, execute/call; object world pose xyz(m),wxyz, held reference 4×4 link6-to-object matrix, joints rad, normalized grip [0,1].
- place_board_bimanual(rt,object_id,arms,goal,support_ids,return_home=True): two arms, two supports, goal world xyz(m),wxyz.

## Preconditions

- len(arms)=2 distinct, len(support_ids)=2; _pick_place uses required_count=2,allow_table=False,yaw symmetries [0,180] degrees,observed_object_feedback=True,.006m/2° steps. Distinct support IDs further checked by support_report.

## Results and exit conditions

- Acquire/capture if not held; carry protects both supports and uses common object feedback, release on both supports then withdraw protecting board/supports, parent record with snapshot.
- Runtime.call uses SkillCall; row includes skill/version/source_sha256/parameters, mode, status/stage/reason, actions_used/remaining_budget, actual_state, evidence, times and postconditions if present. SkillInapplicable records inapplicable, other errors execution_failed; actual native-success control exception propagates after recording.

## Failure modes

- Bad arm count/duplicate arm or support count raises SkillInapplicable before rt.call; child refusal stops parent before later stages.

## Offline coverage

- Synthetic paired board/two supports, actual support geometry and nine-step release, two-stage withdrawal;14 actions completed, goal [0,0,.05]; duplicate arm rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual paired timing, grasp, board slip, physical support stability and task.

## Strengths

- Paired common-object refs and double-support release contract, support predicate checks projected centre.

## Limitations

- Actual S1/S2 source branches, SkillCall records (mode=offline-mock-contract) or orchestration are exercised with synthetic Runtime/certificates/actions/readback replacing native runtime and planning; completed is a mock-contract outcome.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-place-board-bimanual/0.1.0/example.py
python -B -O skills/sim/tower-place-board-bimanual/0.1.0/example.py
```
