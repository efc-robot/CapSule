# sim-place-held-in-region 0.1.0

[中文](SKILL.md)

Place held object in region

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`place`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- place(ctx,obj,region,*,arm=None,near=None,keep_out=(),clearance=.01,above=.08,step=None,margin=None,orientation=None,turns=8). region=(frame,low,high): world 4×4 frame z=0 and local XY rectangle (m), optional fourth semantic support/COM/maximum_height; near world point m, keep_out rectangles or world N×3 convex body; clearance/above/step/margin m, turns per-position yaw candidate cap.

## Preconditions

- arm or holding(obj) must hold target; orientation None preserves tilt, upright aligns longest axis, flat shortest, insert tries body axes. Default step=.02,margin=.01m; upright finer step and 2mm margin. Placement candidates satisfy footprint/keep-out/hold/planning.

## Results and exit conditions

- Native Placing.place chooses candidates, put_down, checks insertion/flat criteria, releases by orientation (upright/insert vertical; flat backoff/up), hold .3s, optional storage support check. Returns arm,spot (world homogeneous [x,y,z,1]),object (actual 4×4), flat may include release_clearance_m.

## Failure modes

- Unheld object ValueError, unavailable placement/incompatible hold, lost hold/support mismatch Unreachable/ExpertFailed; other errors propagate.

## Offline coverage

- Actual public wrapper forwards orientation=upright,clearance=.01,above=.08,turns=8 to stub place, synthetic spot [.05,.02,0,1], unheld refusal.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual region/support, sampling, insertion, contact and release.

## Strengths

- Full delegation of region geometry, orientation, keep-out and release controls.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- Native Placing.place candidate/execution is stubbed, real placement untested.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-place-held-in-region/0.1.0/example.py
python -B -O skills/sim/sim-place-held-in-region/0.1.0/example.py
```
