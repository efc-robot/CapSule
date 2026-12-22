# sim-arm-ready 0.1.0

[中文](SKILL.md)

Return empty arms to ready pose

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`ready`) · [Evidence](evidence/validation.json)

## Inputs and units

- ready(ctx) calls ctx.skills().ready(); Base has arms, held, solvers, model.q, model.arm_indices, home; home comes from robot ready keyframe/initial joint values (rad).

## Preconditions

- Only arms absent from held; copy current q, replace only selected arm indices, preserve others/shared torso. READY_TOLERANCE=.05 rad, deviation≥ threshold requires RRTConnect.

## Results and exit conditions

- solver.move_to_pose_with_RRTConnect(None,goals=[goal]); on PlanningFailed ctx.note('not ready',arm,reason), skip opening that arm; successful/already-ready arm opens; returns None.

## Failure modes

- Planning failure recorded and skipped, no guarantee all empty arms reach ready; other exceptions propagate.

## Offline coverage

- Synthetic left held,q=[.2,.3], only right goal [.2,0] then open; stub PlanningFailed produces no opening, note not ready.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual ready keyframe, complete RRTConnect/collision, safety and trace.

## Strengths

- Held arms, other axes preserved; opening withheld after plan refusal.

## Limitations

- Example uses digest-pinned actual public entry and selected MotionSolver/Base/Motion methods; native planner and physical ctx are stubs, trace=None.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/sim-arm-ready/0.1.0/example.py
python -B -O skills/sim/sim-arm-ready/0.1.0/example.py
```
