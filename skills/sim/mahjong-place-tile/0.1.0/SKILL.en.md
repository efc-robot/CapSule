# mahjong-place-tile 0.1.0

[中文](SKILL.md)

Rightmost placement with immutable receiver reference

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/place.py) (`run_place`) · [Evidence](evidence/validation.json)

## Inputs and units

- run_place(env,emit_action,out,receiver_reference,expected_job_id); receiver_reference dict/JSON path with schema=immutable_receiver_reference_v1, arm_tag=right_arm, object_label=mahjong9_0, nonempty evidence_id, object_in_link6 4×4/flat16. out same-job command boundary.
- env_idx=0, world xyz(m),wxyz pose, six-joint radians, normalized grip [0,1]. emit_action(command,metadata) advances exactly one native step and owns native reward/recording; live host requires provenance and scene guards.

## Preconditions

- Homogeneous ref, orthonormal atol1e-5, det≥.999; single env,600 steps, nonterminal, target/other Zup<30°/Yup<7°, first reward consumed; current fixed-ref error≤.010 m/10°; fresh runtime_target, upright peer, slot AABB margin .0015 m, same-job grip commands.

## Results and exit conditions

- Prefer combined transit to goal+20 mm then .003 m descent; finite high transit fallback (at least goal+80 mm or max box top+corner radius+2 mm), continuous translation/SLERP AABB enclosure with eight subarcs on rejection, .001 m margin, held tile vs hand boxes only. Budget precheck, max100 actions, legal IK change≤.20 rad, tool≤.015 m/12°, idle left≤.08 rad, target drift≤.002 m, reference≤.010 m/10°.
- Gradual both-hand opening steps max(1,ceil(max(1−rg,1−lg)/.15)), then one observation. Support diagnostic bottom error<.003 m, Yup<7°, XY error<.015 m, not an opening gate. Returns status,counts_as_success,native_begin/end,place_actions,remaining_budget,released,native_terminal_success,extra; only host end and success counts official success; writes mahjong_rightmost_place/ logs.

## Failure modes

- Invalid reference/scene/slot/budget, sweep recheck, IK/tracking/slip reject by status; try exceptions place_exception.

## Offline coverage

- Synthetic bboxes, same-job, ideal IK/object following,19 actions, supported_release_observed, released=true, native_terminal_success=false; invalid certificate zero-action rejection.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual contact/support, force, collision, reward and terminal success.

## Strengths

- Fixed reference, measured rightmost target and continuous geometry rechecks, native success authority retained.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Archive lacks adjacent assets; example resolves published robodojo-mahjong NPZ by actual digest to archived names. Missing enabled_collision_bounds.json is substituted only with explicit synthetic bounds; real runtime requires actual asset data.
- Object-box sweep does not cover gripper/full robot; support observation is not force evidence.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/mahjong-place-tile/0.1.0/example.py
python -B -O skills/sim/mahjong-place-tile/0.1.0/example.py
```
