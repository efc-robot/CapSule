# sim-release-retreat 0.1.0

[中文](SKILL.md)

Release held object and retreat

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`release`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- release(ctx,arm): public arm only; native Motion.release(arm,upward=0.,backoff=0.,settle=0.) supports vertical/backoff m and wait s, public defaults used.

## Preconditions

- arm must exist in held (source pop), with grasp.open_gap(m), target.names, carried/riders, carry_permissions, supports; solver supplies detach/open/sync/TCP/planning.

## Results and exit conditions

- Pop/open to grasp.open_gap, deduplicated detach of object/payload/riders, revoke carry permissions, sync; default retreat TCP −X .05/.03m (without then with lift), RRTConnect, short .02m out then up, or vertical fallback; finally revoke finger permissions for target/carried/riders/supports. Public return None.

## Failure modes

- Unheld arm KeyError; planner error propagates with finally permission cleanup; object may already be released before retreat fails.

## Offline coverage

- Actual Motion.release and pinned standoff; mock detach box, first retreat −.05m, permission cleanup; stub retreat refusal still cleans permissions.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual gripper/load release, collision, fallback routes and physical retreat.

## Strengths

- Detaches planning attachments and finally clears permissions.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-release-retreat/0.1.0/example.py
python -B -O skills/sim/sim-release-retreat/0.1.0/example.py
```
