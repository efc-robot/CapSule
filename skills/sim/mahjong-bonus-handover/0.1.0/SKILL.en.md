# mahjong-bonus-handover 0.1.0

[中文](SKILL.md)

Bonus handover with immutable references

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/bonus_handover.py) (`run_handover`) · [Evidence](evidence/validation.json)

## Inputs and units

- run_handover(env,emit_action,out,pickup_subdir='mahjong_bonus_pickup'); same-job pickup result.json and first_grasp_reference.json (original_row=397, reset_allowed=false, object_in_left_link6 4×4). handover_prior_415_490.npz prior.
- env_idx=0, world xyz(m),wxyz pose, six-joint radians, normalized grip [0,1]. emit_action(command,metadata) advances exactly one native step and owns native reward/recording; live host requires provenance and scene guards.

## Preconditions

- Single env, 600 steps, original pickup name and certified-lift status, finite 4×4 left ref, matching prior SHA; target Zup<30°/other Yup<7°; left ref error≤10 mm/10°, left entry≤15 mm/5°, right entry≤5 mm/3°, bonus within5 mm of pickup endpoint, ≥75 remaining actions.

## Results and exit conditions

- Original 75-row dual-tool prior, legal IK step≤.20 rad, up to six subdivision levels; max100 actions, tracking≤15 mm/12°, fixed ref≤10 mm/10°. Row466 right grip≤.65 and strict .10.. .21 m tool/object distance freezes right ref; row468 right error≤5 mm/5°, left stable and right grip<.65 before row469 left release.
- Row489 requires left grip>.85/right<.65, right ref error≤10 mm/10°, right tool/object/left-relative displacement each>10 mm, object z>.835 m; writes certified receiver and physical_transfer_verification JSON on pass. Returns status,counts_as_success=false,native_begin/end,actions,remaining_native_budget,last_original_row,left_reference_reset=false,right_reference_row,right_dual_close_stable,right_only_physical_carry_verified,next,extra.

## Failure modes

- Missing pickup reference, provenance/entry/budget mismatch, exhausted IK subdivision, guard failure or unstable receiver refuse; exceptions stopped_exception.

## Offline coverage

- Actual 75-row prior with synthetic tool/object feedback,75 actions, ref466/certificate489, returns right_only_physical_carry_observed, counts_as_success=false; missing pickup provenance zero-action refusal.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual hold/dual contact, right-only load, real transfer and native task.

## Strengths

- Receiver reference is never recaptured; dual hold before release and independent right-only carry checks.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Archive lacks adjacent assets; example resolves published robodojo-mahjong NPZ by actual digest to archived names. Missing enabled_collision_bounds.json is substituted only with explicit synthetic bounds; real runtime requires actual asset data.
- Synthetic reference and object-following exercise source gates only.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/mahjong-bonus-handover/0.1.0/example.py
python -B -O skills/sim/mahjong-bonus-handover/0.1.0/example.py
```
