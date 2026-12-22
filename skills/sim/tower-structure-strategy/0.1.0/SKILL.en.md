# tower-structure-strategy 0.1.0

[中文](SKILL.md)

Tower role-based S2 orchestration

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/tower_strategy.py) (`run`) · [Evidence](evidence/validation.json)

## Inputs and units

- run(env,emit,last,out): original scene_adapter.build_runtime reads reset_asset_binding.json,continuous_states.jsonl,geometry_assets/inherited_grasp_template; single native env, emit S0,last prior command,out same job.

## Preconditions

- Original build_runtime binds block_<category>_<instance>, reset bottoms median table within .004m, last six history states adopted. structure_plan requires four cubes(category2), two boards(0/4 by width), cap1, roof3; measured completed supports/held entry and prerequisites preserved.
- Base span .8×large-board width, upper supports .74×small-board width; uncommitted base checks future pickup sweeps and group placement; dependency goals base pair, base_bridge, middle pair, upper_bridge, cap, roof; goals world xyz(m),wxyz.

## Results and exit conditions

- run skips/records preserve; paired place_board_bimanual, single pick_place_block (empty supports allow_table; base/middle yaw [0,90,−90,180] and upright free, cap/roof [0,180]; all return_home); writes tower_plan_progress.json after atom, whole_tower_complete=false.
- After all children complete, at most min(30,remaining budget) native final observations, stop on end; returns results,native_end_flag,native_success (native host flags), no new success criterion.

## Failure modes

- Noncompleted child returns S1_stopped,reason,stage,results,native_steps; scene assets/roles/prerequisite mismatch raises from build_runtime/structure_plan.

## Offline coverage

- Actual S2 run with stub runtime/role plan/two S1 children: preserve skipped, single base then paired, four budget observations,native_success=false; first child refusal S1_stopped, zero observations.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual role/geometry plan, full eight atomic actions, assets and native reward.

## Strengths

- Explicit single/paired dispatch, preserved supports, fail-stop and native success authority.

## Limitations

- Example stubs build_runtime/structure_plan/S1 actions; actual asset reconstruction and full role planning not exercised. Native geometry_assets and other records required.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-structure-strategy/0.1.0/example.py
python -B -O skills/sim/tower-structure-strategy/0.1.0/example.py
```
