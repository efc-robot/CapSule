# tower-support-contact 0.1.0

[中文](SKILL.md)

Support projection and height contact predicate

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/support_release.py) (`support_report`) · [Evidence](evidence/validation.json)

## Inputs and units

- support_report(object_pose,object_vertices,supports,required_count=1,table_height=None,gap_limits=(-.001,.003)); object world xyz(m),wxyz, local N×3 vertices(m); supports entries id,pose,vertices; table_height world tabletop z(m), gap_limits m.

## Preconditions

- Distinct support identities, valid vertices/poses for XY convex hulls.

## Results and exit conditions

- Object bottom, mean projected vertex center; support gap=bottom−max(support_z), XY hull LP overlap, gap within inclusive bounds for geometric_contact. Clip actual overlap polygons, union convex hull checks center (tolerance1e-6). supported=contact count≥required_count and projected center inside, or table_gap within limits with required_count=1.
- Returns supported,details (object,vertical_gap_m,projection_overlap,center_inside,geometric_contact),projected_center_supported,table_gap_m,required_count,scope.

## Failure modes

- Duplicate id ValueError; hull/pose exceptions propagate; insufficient overlap/center/height returns false.

## Offline coverage

- Synthetic board passes two distinct supports, single fails required2, table fallback passes required1, +10mm height fails; duplicate id rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual contact forces, mesh, dynamic support or post-release stability.

## Strengths

- Actual overlap polygon hull and height checks for multi-support geometry.

## Limitations

- Convex projection/vertex mean geometry approximation, no contact-force or actual COM proof.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-support-contact/0.1.0/example.py
python -B -O skills/sim/tower-support-contact/0.1.0/example.py
```
