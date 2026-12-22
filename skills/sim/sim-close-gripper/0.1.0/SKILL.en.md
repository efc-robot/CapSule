# sim-close-gripper 0.1.0

[中文](SKILL.md)

Close simulator gripper

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`close_gripper`) · [Evidence](evidence/validation.json)

## Inputs and units

- close_gripper(ctx,arm): ctx.solver(arm), host arm name, no gap parameter.

## Preconditions

- Valid context/solver and arm; original MotionSolver.close_gripper calls gripper(0.), .6 s control time,25 Hz.

## Results and exit conditions

- gap=0 m, positive-gap shortcut does not apply, sends 15 ctx.step({arm.name+'_gripper':[[0.]]}); returns None, trace records if enabled.

## Failure modes

- Host/arm errors propagate; no object/contact/load success acceptance.

## Offline coverage

- Mock right receives 15 zero-gap commands; nonexistent arm KeyError.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual grip feedback/force, safety and trace.

## Strengths

- Fixed close target reuses original timed commands.

## Limitations

- Example uses digest-pinned actual public entry and selected MotionSolver/Base/Motion methods; native planner and physical ctx are stubs, trace=None.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/sim-close-gripper/0.1.0/example.py
python -B -O skills/sim/sim-close-gripper/0.1.0/example.py
```
