# sim-braced-drawer 0.1.0

[中文](SKILL.md)

Braced slider drawer motion

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`braced_drawer`) · [Evidence](evidence/validation.json)

## Inputs and units

- ctx: Table-1000 expert context; ctx.skills() exposes scene Skills and ctx.solver(arm) motion solver; arm, object/part/body names must match scene.
- braced_drawer(ctx,obj,name,amount=None): obj and slider joint name, amount absolute opening m, None closes; public entry calls semantic._open/_close(...,brace=True).

## Preconditions

- Original drawer_joints.slider resolves joint; both hands empty (no held, arms≥2). Actual brace uses housing material with translation≤5mm, rotation≤2°, other sliders within5mm of lower limit; base cannot move while braced.

## Results and exit conditions

- Open selects nearest active arm and enters brace, grasps handle with then=direction×remaining opening, max_angle=20°, base=False; up to3 pulls, least=.25, drag=(obj,j.child), read opening and release; close pushes opening+.003m in negative joint direction, checks closed. Checked operations invoke stability and retry. Original return None.

## Failure modes

- Occupied hands ValueError; missing support, unreachable motion or opening/closed unmet fail via host; movement ExpertFailed releases then propagates; no silent unbraced fallback.

## Offline coverage

- Actual _open/_close logic with stub slider, brace/stability, grasp/push/pull; opens .05m, closing push .053m, final0; occupied hand rejected.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual housing/joint stability, brace contacts, slider constraints and load.

## Strengths

- Separate brace context and empty-hand gate, absolute opening convention.

## Limitations

- This run uses the digest-pinned public entry and specified archive methods where applicable; native ctx, planner, world and physical feedback are synthetic stubs, trace=None; no actual planning or motion.
- Brace/stability contexts are stubs, no physical 5mm/2° proof.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/sim-braced-drawer/0.1.0/example.py
python -B -O skills/sim/sim-braced-drawer/0.1.0/example.py
```
