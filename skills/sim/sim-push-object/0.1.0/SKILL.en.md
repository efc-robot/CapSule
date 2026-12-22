# sim-push-object 0.1.0

[中文](SKILL.md)

Push object along world direction

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`push`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- obj scene object name, optional part/body geometric component, shape/offset explicit geometry and body-relative rigid transform; world positions/heights in m, joints and angle parameters mostly rad.
- push(ctx,obj,part=None,*,direction,distance,arm=None,shape=None,offset=None,body=None): world 3D direction, distance m, specified arm or free-arm candidates.

## Preconditions

- Valid target, nonzero direction; native Motion.push normalizes direction. Enumerates push_contacts, computes remaining travel from observed displacement, tries without lift first (braced excludes additional lift), precontact .03m, IK/path and finger permissions.

## Results and exit conditions

- Native push executes closed-hand contact, world straight drag or braced push, measures moved distance along direction; returns arm,tilt (downward tilt rad),moved (m). Retreat PlanningFailed records no retreat and still returns the push result.

## Failure modes

- No reachable push raises Unreachable; planner/host errors propagate or follow original candidate retry. Entry reports measured moved, without a separate minimum displacement gate.

## Offline coverage

- Actual wrapper forwards box/right/world +X/.04m; stub returns arm=right,tilt=0,moved=.04; synthetic planner refusal propagates.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Real contacts, direction normalization, IK, pressure and actual displacement.

## Strengths

- Explicit target and world displacement interface.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- Native Motion.push planning and motion are stubbed.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-push-object/0.1.0/example.py
python -B -O skills/sim/sim-push-object/0.1.0/example.py
```
