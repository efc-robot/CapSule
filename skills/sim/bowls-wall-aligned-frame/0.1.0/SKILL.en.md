# bowls-wall-aligned-frame 0.1.0

[中文](SKILL.md)

Grasp frame from opposing wall normals

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/rim_frames.py) (`wall_aligned_rotation`) · [Evidence](evidence/validation.json)

## Inputs and units

- outer_normal, inner_normal, outward_radial: finite local-object 3-vectors; object_rotation local-to-world 3×3 rotation. Vectors are dimensionless.

## Preconditions

- Norm≥1e-10, outer·inner<0; closing=unit(outer−inner) signed toward radial; local down=[0,0,-1] projected orthogonal to closing must be nondegenerate; object_rotation orthonormal det>0.

## Results and exit conditions

- Unit tangent from projection, third axis unit(cross(tangent,closing)); returns world 3×3 object_rotation@column_stack(tangent,closing,cross).

## Failure modes

- ValueError for malformed/degenerate normal, nonopposing faces or invalid object rotation.

## Offline coverage

- ±X normals, +X radial and object Z rotation 90°: columns −Z,+Y,+X, determinant 1; same-facing walls and vertical closing rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual wall-normal extraction, grasp/contact and reachability.

## Strengths

- Derived entirely from supplied wall geometry.

## Limitations

- Local down is object −Z; no position, force or gripper gap estimation.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/bowls-wall-aligned-frame/0.1.0/example.py
python -B -O skills/sim/bowls-wall-aligned-frame/0.1.0/example.py
```
