# sim-make-room 0.1.0

[中文](SKILL.md)

Reposition base for world TCP goals

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`make_room`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- make_room(ctx,poses,arms=None,path=False): world 4×4 TCP pose candidates/path groups, optional arms list, path indicates path feasibility. Native Base.make_room also accepts need,touch,relocate,evaluate; public wrapper does not expose them.

## Preconditions

- Reject braced; no base returns; base_for proposes reachable-margin base (x,y m,yaw rad); no chosen returns. BASE_TOLERANCE=(.005m,1°), skip if both travel and combined turns below twice tolerance.

## Results and exit conditions

- drive turns, travels forward/backward then turns; base_route checks full robot/payload, retries after ready of empty arms if needed. move_base each waypoint according to tolerance; records room/route/relocated, returns None.

## Failure modes

- braced or no clear route ctx.fail; no base/no chosen/tiny move return None without reach guarantee; execution errors propagate.

## Offline coverage

- Actual Base.make_room/drive, synthetic base_for x=.1m, right/path=true, one .1m travel; braced refusal.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual mobile-base navigation, payload sweep and reach.

## Strengths

- Original retry with free arms ready and braced movement veto.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- base_for/base_route/move_base are stubs.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-make-room/0.1.0/example.py
python -B -O skills/sim/sim-make-room/0.1.0/example.py
```
