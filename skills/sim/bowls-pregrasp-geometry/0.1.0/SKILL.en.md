# bowls-pregrasp-geometry 0.1.0

[中文](SKILL.md)

Conservative three-bowl pregrasp geometry

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/approach_geometry.py) (`derive_pregrasp`) · [Evidence](evidence/validation.json)

## Inputs and units

- grasp is world link6 4×4 rigid pose; object_poses exactly bowl0/1/2 world rigid poses; object_local_bbox homogeneous asset local min/max (2×3 m). table is official_layout['Table'] with default_ori (wxyz), default_pos (m), scale (full extents m). hand_geometry contains q_range_m=[0,.044], three link6/7/8 records with local_bbox_m, origin_in_link6_m, q_axis_in_link6, installation_rotation_rpy_in_link6.

## Preconditions

- Finite rigid poses, last row [0,0,0,1], orthonormal rotations det>0; bbox max>min per axis; flat table quaternion [1,0,0,0], positive size; installation rotation [0,0,0], retreat −grasp X axis requires z>0.

## Results and exit conditions

- World AABBs for three bowls/table inflated by .020 m; each hand link envelope unions its q=0,.044 endpoints. Compute analytic last closed overlap upper tail along retreat; distance=tail+1e-9 m, rotation unchanged; each link/obstacle endpoint has positive gap on at least one axis.
- Returns (approach 4×4,audit dict): distance_m, inflated_zero_margin_tail_m, obstacle_margin_m, numerical_epsilon_m, direction_world, q_range_m, source_link_envelopes, inflated_obstacle_bboxes_m, endpoint_separations, method, geometry_scope, margin_provenance, physical_safety_proven=false, native_full_chain_still_required=true.

## Failure modes

- GeometryError (ValueError) for setup/fields; CandidateGeometryError for non-upward retreat, unbounded overlap, unresolved separation; missing keys can propagate.

## Offline coverage

- Synthetic three bowls, three hand boxes and table: distance .060000001 m, z=.260000001 m, 12 separated endpoints; one link q-axis excursion .044 m increases retreat to .104000001 m; non-upward retreat and missing bowl rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual hand cache, asset mesh, full robot chain and swept/contact behavior.

## Strengths

- Analytic intervals rather than a sampled distance grid; explicitly scoped non-physical geometry.

## Limitations

- 20 mm is an experimental hypothesis, 1e-9 merely breaks numerical tangency; entry accepts hand_geometry directly, does not run load_hand_geometry source-hash check.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/bowls-pregrasp-geometry/0.1.0/example.py
python -B -O skills/sim/bowls-pregrasp-geometry/0.1.0/example.py
```
