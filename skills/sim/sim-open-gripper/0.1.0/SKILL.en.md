# sim-open-gripper 0.1.0

[中文](SKILL.md)

Open simulator gripper

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`open_gripper`) · [Evidence](evidence/validation.json)

## Inputs and units

- open_gripper(ctx,arm,gap=None): ctx.solver(arm) MotionSolver, arm host arm name, gap pad spacing m; None uses solver default OPEN_GAP=.08 m.

## Preconditions

- Original solver.gripper clips gap to [0,arm.max_gap], default GRIPPER_TIME=.6 s, CONTROL_HZ=25; valid arm/ctx and action stepping required.

## Results and exit conditions

- If gap>0 and abs(finger_gap−gap)<.002 m, send once; else max(1,round(.6/.04))=15 ctx.step({arm.name+'_gripper':[[gap]]}) calls; public entry returns None. Original traced records when ctx.trace enabled.

## Failure modes

- Unknown arm/host errors propagate; entry does not independently verify actual opening.

## Offline coverage

- Mock max_gap=.06 m clips default to .06,15 steps; .02→.021 m one step; unknown arm KeyError.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual gripper drive, physics, state and trace recording.

## Strengths

- Original solver gap clipping, near-opening shortcut and control period.

## Limitations

- Example uses digest-pinned actual public entry and selected MotionSolver/Base/Motion methods; native planner and physical ctx are stubs, trace=None.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/sim-open-gripper/0.1.0/example.py
python -B -O skills/sim/sim-open-gripper/0.1.0/example.py
```
