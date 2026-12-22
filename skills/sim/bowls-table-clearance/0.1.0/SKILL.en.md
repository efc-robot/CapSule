# bowls-table-clearance 0.1.0

[中文](SKILL.md)

Signed source-vertex/table clearance

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/table_lift_evidence.py) (`signed_clearance`) · [Evidence](evidence/validation.json)

## Inputs and units

- vertices are rigid-body local N×3 points (m, instance scale baked once); object_pose_env environment-relative 4×4 pose; env_origin world translation 3-vector (m); tabletop_world world tabletop z (m).

## Preconditions

- T shape 4×4, origin length 3 finite; caller supplies nonempty finite vertices and correct transform. Source explicitly checks only T/origin, not all vertices or rotation rigidity.

## Results and exit conditions

- Add origin to translation, world=vertices@R.T+t. First minimum-z index; return source_min_world_z_m, actual_tabletop_world_z_m, signed_source_clearance_m=min_z−tabletop, support_cached_vertex_index, support_world_point_m, source_pose_world, source_pose_input_frame, env_origin_world_translation, source_scale_already_baked=true, not_cooked_or_skin_clearance=true.

## Failure modes

- Invalid T/origin raises ValueError invalid_live_pose_frame; empty/malformed vertices may raise NumPy errors. Negative clearance is a diagnostic value.

## Offline coverage

- Nonzero origin yields lowest point [1,2.2,.78] m; tabletop .77/.79 gives +.01/−.01 m, length-2 origin rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual USD vertex baking, cooked geometry, contact reports and support release.

## Strengths

- Explicit environment-relative/world frames and minimum-point evidence.

## Limitations

- Source geometry clearance only; no physical support, collision skin or payload inference.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/bowls-table-clearance/0.1.0/example.py
python -B -O skills/sim/bowls-table-clearance/0.1.0/example.py
```
