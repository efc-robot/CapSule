# sim-bimanual-handover 0.1.0

[中文](SKILL.md)

Bimanual held-object handover

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`handover`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- handover(ctx,obj,*,to=None,need=None): obj already held; to receiver arm, None chooses other arm or need.arms; need optional InHand required future hold.

## Preconditions

- holding(obj) must return giver; nonempty held['riders'] loaded container rejected; carried parts extend target.names. Receiver planning world temporarily permits object/giver fingers contact.

## Results and exit conditions

- Original Handing.hand_over tries finite candidates, giving RRTConnect, recomputes receiver grasp from actual body pose, .05m pregrasp, held closure check before attach and giver release. Returns arm,giver,grasp,tcp_object (receiver TCP-relative object 4×4),pose (handoff 4×4); finally restores temporary receiver permission.

## Failure modes

- Unheld/loaded container ValueError, no reachable handoff Unmet, closure failure ExpertFailed; host errors propagate.

## Offline coverage

- Actual Handing.handover delegates stub hand_over, left→right, permission restored; loaded riders rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Real receiver planning, closure and transferred load.

## Strengths

- Receiver-first closure/release and finally-scoped collision allow.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- Motion execution in hand_over is stubbed.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-bimanual-handover/0.1.0/example.py
python -B -O skills/sim/sim-bimanual-handover/0.1.0/example.py
```
