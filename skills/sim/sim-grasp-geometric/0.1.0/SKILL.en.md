# sim-grasp-geometric 0.1.0

[中文](SKILL.md)

Scene geometry grasp and approach candidates

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`grasp`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- obj scene object name, optional part/body geometric component, shape/offset explicit geometry and body-relative rigid transform; world positions/heights in m, joints and angle parameters mostly rad.
- grasp(ctx,obj,part=None,*,arm=None,shape=None,offset=None,body=None,point=None,approach=None,then=None,max_angle=None): point preferred world contact (m), approach world direction, then subsequent displacement(m), max_angle rad scalar/list.

## Preconditions

- _target_attempts selects targets, ordinary whole-body frame first, explicit targets grouped; rim/container with no approach uses −Z, default angle15°. Native grasp rejects unprepared flat thin objects; reach, closure and physical hold measured.

## Results and exit conditions

- relaxed tries max_angle list in order on Unreachable, prioritizes Unmet; only no reachable grasp continues target group. Native Grasping.grasp tries candidates/pregrasp/closure/hold and returns arm,grasp,supports,finger_gap,regrasps,choice_s,tcp_object,closure_check etc.

## Failure modes

- Unreachable/Unmet for no grasp, ValueError for unprepared flat thin object; other planning/check errors propagate.

## Offline coverage

- Actual wrapper/relaxed with stub grasp refuses .1rad, accepts .3rad left; all angles refused propagates no reachable grasp.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Real candidate geometry, IK, closure/contact and scene execution.

## Strengths

- Preserves angle ordering, target grouping and failure types.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- grasp action returns are stubbed; thin preparation and physical closure untested.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-grasp-geometric/0.1.0/example.py
python -B -O skills/sim/sim-grasp-geometric/0.1.0/example.py
```
