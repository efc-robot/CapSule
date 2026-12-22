# sim-slide-to-table-edge 0.1.0

[中文](SKILL.md)

Pressure drag to a graspable table edge

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`slide_to_edge`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- slide_to_edge(ctx,obj,part=None,*,arm=None,body=None): public target(obj,part,body=body) and arm delegate ThinPicking.slide_to_edge; default height=.1m, measured table edges/object geometry.

## Preconditions

- Free/specified arms, table_edges and PreparationSearch; each _slide_segment checks material pressure, support/sweep, retains committed edge/landing.

## Results and exit conditions

- Initial budget ceil(remaining_command_m/budget_span_m)+1, retain segments; return result with segments (arm,edge,overhang etc.) only if measured overhang_m≥required_overhang_m and _edge_grasp_available. At exhausted budget retry up to MAX_REGRASPS=2, add max(1,ceil(...)) by remaining travel.

## Failure modes

- Budget exhaustion with insufficient overhang ctx.fail; search/planning/pressure errors propagate.

## Offline coverage

- Actual ThinPicking.slide_to_edge loop; two stub segments reach overhang .02m; persistent zero overhang rejects after seven segments.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual pressure, contact material, support and edge IK.

## Strengths

- Reobserves after each segment, bounded budget.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- _slide_segment, _edge_grasp_available and search are stubs.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-slide-to-table-edge/0.1.0/example.py
python -B -O skills/sim/sim-slide-to-table-edge/0.1.0/example.py
```
