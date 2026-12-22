# sim-pick-with-lift 0.1.0

[中文](SKILL.md)

Pick with measured lift

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`pick`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- obj scene object name, optional part/body geometric component, shape/offset explicit geometry and body-relative rigid transform; world positions/heights in m, joints and angle parameters mostly rad.
- pick(ctx,obj,part=None,*,arm=None,shape=None,offset=None,body=None,point=None,approach=None,height=.10,max_angle=None,need=None,base=True); height m, angle rad, need future InHand constraints, base enables base motion.

## Preconditions

- Ordinary target calls grasp(...,then=(0,0,height),closure_only_record=True), plate may try narrow features before edge preparation, other thin routes disallow point/approach/max_angle overrides; upright need prefers whole body, specific gravity_release/hanging fallback. height>0 required by lift_grasp.

## Results and exit conditions

- Use held target, prepare_thin_lift when needed; native lift_grasp probes min(.02,height)m then remaining lift, hold .2s per segment, actual rise≥min(.05,requested/2)m with opposing pad contact and held-point slip≤.010m; failure cleans/releases. Grasp result plus rise,lift_check,finger_gap,tcp_object etc.

## Failure modes

- Incompatible thin overrides/nonpositive height ValueError; unreachable/need unmet, insufficient lift or lost hold fail via host.

## Offline coverage

- Actual Grasping.pick with stub grasp/lift_grasp, height=.06,base=false returns synthetic rise=.06; actual thin route rejects point override.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual proof lift, pad contact/lost hold, thin preparation and trajectory.

## Strengths

- Public entry distinguishes thin preparation and required lift proof.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- lift_grasp here is a stub, no proof of physical rise/contact gates.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-pick-with-lift/0.1.0/example.py
python -B -O skills/sim/sim-pick-with-lift/0.1.0/example.py
```
