# mahjong-bonus-pickup 0.1.0

[中文](SKILL.md)

Left bonus pickup after three exposed tiles

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/bonus_pickup.py) (`run_bonus`) · [Evidence](evidence/validation.json)

## Inputs and units

- run_bonus(env,emit_action,out): env.kong target labels, robot_manager, layout_manager, reward, step/budget; out same-job directory with identity.json, suffix_actions.jsonl, bonus_collision_equivalence.json. Uses recorded rows 380..414 pose and grip prior.
- env_idx=0, world xyz(m),wxyz pose, six-joint radians, normalized grip [0,1]. emit_action(command,metadata) advances exactly one native step and owns native reward/recording; live host requires provenance and scene guards.

## Preconditions

- case prefix make_kong__, same-job identity and final completed command boundary match, single env, step_lim=600; equivalent=true, actual_instance and category bounds SHA match asset record; target Zup<30°, other hand Yup<7°, only final reward stage pending.
- Bonus initial pose within .005 m/3° of archived REFERENCE; pinned grasp_prior_380_415.npz digest; legal joint representations and limits, remaining budget≥estimate+2, max 180 pickup actions; 80-action suffix reserve advisory only.

## Results and exit conditions

- High withdrawal/diagonal/descent to original pose, open only at high clearance, RightPrepare readies right in parallel; each joint jump≤.20 rad, tool tracking≤.015 m/12°, prepared right joint drift≤.08 rad; maintain hand conditions. Row397 freezes left link6/object reference; drift≤.010 m/10°, observed lift>.010 m certifies.
- Writes mahjong_bonus_pickup/ state, plan, first_grasp_reference, result etc.; returns status,counts_as_success=false,native_begin/end,bonus_actions,remaining_native_budget,advisory_transfer_final_steps/advisory80_remaining,fixed_reference_created,pickup_reference_certified_by_lift,next,extra.

## Failure modes

- same_job_case_mismatch, asset/pose/budget mismatches, IK/tracking/fixed-reference or terminal refusal; errors in try return stopped_exception; initial directory errors propagate.

## Offline coverage

- Actual 35-row prior with synthetic same-job/ideal IK/object-following,72 actions, native_end172, row397 ref, returns bonus_pickup_lift_observed with counts_as_success=false; wrong case refuses with zero actions.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Real grasp, asset equivalence, dual-arm clearance, native reward and handover.

## Strengths

- Immutable reference, per-step observed gates, budget and same-job provenance.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Archive lacks adjacent assets; example resolves published robodojo-mahjong NPZ by actual digest to archived names. Missing enabled_collision_bounds.json is substituted only with explicit synthetic bounds; real runtime requires actual asset data.
- Mock object following is synthetic host feedback, not evidence of actual pickup.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/mahjong-bonus-pickup/0.1.0/example.py
python -B -O skills/sim/mahjong-bonus-pickup/0.1.0/example.py
```
