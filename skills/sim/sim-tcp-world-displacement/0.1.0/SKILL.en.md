# sim-tcp-world-displacement 0.1.0

[中文](SKILL.md)

World-frame TCP straight displacement

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`move_by_displacement`) · [Evidence](evidence/validation.json)

## Inputs and units

- move_by_displacement(ctx,arm,x=0.,y=0.,z=0.,drag=None,least=1.): world displacement m, optional drag (object,body) moved via held part, least minimum acceptable fraction; delegates ctx.skills().move_by_displacement(arm,(x,y,z),drag,least).

## Preconditions

- Motion gets solver, held supports and drag/riders/contacts, sets constraint_arrival; straight first full screw, on failure stow and allowed PARTIALS (.75,.5,.25)≥least, then torso routes. Actual planner/geometry required.

## Results and exit conditions

- Returns fraction from actual straight call; finally restores original constraint_arrival, releases drag/rider temporary permissions and held-support permissions. No drag needs none of those permissions.

## Failure modes

- Planner/host errors propagate; least is a planning-option threshold, no independent complete wrapper validation.

## Offline coverage

- Synthetic displacement [.04,0,-.02] m, least=.5, stub straight returns .75; planning refusal restores original constraint_arrival.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual screw/RRT, drag/rider/support permissions, collision/trajectory and trace.

## Strengths

- Original method restores constraint on exit/failure and returns partial fraction.

## Limitations

- Example uses digest-pinned actual public entry and selected MotionSolver/Base/Motion methods; native planner and physical ctx are stubs, trace=None.
- Example covers no-drag path only; .75 is stub planning feedback.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/sim-tcp-world-displacement/0.1.0/example.py
python -B -O skills/sim/sim-tcp-world-displacement/0.1.0/example.py
```
