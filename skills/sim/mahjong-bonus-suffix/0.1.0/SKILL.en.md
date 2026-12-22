# mahjong-bonus-suffix 0.1.0

[中文](SKILL.md)

Same-job three-stage bonus orchestration

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/bonus_suffix.py) (`run`) · [Evidence](evidence/validation.json)

## Inputs and units

- run(env,emit_action,out): out contains identity.json, suffix_actions.jsonl and stage evidence; env supplies current native step, single environment and scene/robot.
- env_idx=0, world xyz(m),wxyz pose, six-joint radians, normalized grip [0,1]. emit_action(command,metadata) advances exactly one native step and owns native reward/recording; live host requires provenance and scene guards.

## Preconditions

- identity case starts make_kong__; read_same_job_hold_grips checks job/out, single env600 steps nonterminal, matching final submitted/completed step/metadata, four command keys, finite 6/1 axes and grip∈[0,1].

## Results and exit conditions

- Save entry target diagnostic, then run_bonus, run_handover, run_place. Pickup status=bonus_pickup_lift_observed, certified is True; handover status=right_only_physical_carry_observed, verified is True; certificate same status, reset_allowed=false, physical right_only_carry_verified=true, verified_native_step=current step before placement.
- Returns result with status,counts_as_success=false,native_begin,native_budget=600,pickup/handover/placement as reached; sequence returned status bonus80_sequence_returned,native_end,complete_case_claim=false; writes bonus80_result.json.

## Failure modes

- Wrong case or continuity error raises; status refusals pickup_not_certified/handover_not_certified/receiver_certificate_invalid; file/stage exceptions propagate.

## Offline coverage

- Actual orchestration with synthetic job/target and three stage stubs: matching certificate step yields pickup→handover→place; wrong step omits place; both counts_as_success=false, zero physical actions.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Real combined three-stage loop, native task success and actual same-job certificates.

## Strengths

- Explicit sequential certificate gates at current boundary, no continuation after refusal.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Archive lacks adjacent assets; example resolves published robodojo-mahjong NPZ by actual digest to archived names. Missing enabled_collision_bounds.json is substituted only with explicit synthetic bounds; real runtime requires actual asset data.
- Stage returns here are stubs; actual substage mock contracts tested separately.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/mahjong-bonus-suffix/0.1.0/example.py
python -B -O skills/sim/mahjong-bonus-suffix/0.1.0/example.py
```
