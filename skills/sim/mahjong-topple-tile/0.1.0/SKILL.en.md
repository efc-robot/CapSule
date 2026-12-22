# mahjong-topple-tile 0.1.0

[中文](SKILL.md)

Topple one standing tile

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/__init__.py) (`topple_tile`) · [Evidence](evidence/validation.json)

## Inputs and units

- topple_tile(motion,label): motion has env, tool() world link6 xyz(m),wxyz, move(goal,stage,spacing,deg); label resolved by layout; caller prepares closed hand and guard.

## Preconditions

- Finite read_pose, initial Yup<7°; style.template uses validated_push_style.npz source_object_pose/link6_world transformed relative to target, normalized planar forward, pre offset −.012 m forward/+ .008 m up.

## Results and exit conditions

- high=pre with z=max(tool_z,pre_z+.04), move high(.012m,6°), lower(.008m), precontact, all template waypoints; if measured 7<Yup<80° and30≤Zup<85°, at most ten .002 m forward extensions (step .0021 m,3°), stop once Zup<30°; retreat .05 m/back and .05 m/up, return None only when Zup<30°.

## Failure modes

- Nonupright ValueError expected upright tile; not faceup after retreat RuntimeError; Motion/resource errors propagate, optional CAP_REVEAL_ARM_AUDIT extension log.

## Offline coverage

- Actual 26-point template and mock motion,30 moves (26 contact), mocked faceup feedback passes; duplicate call rejects nonupright.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual contact, partial-topple extension, hand and collision.

## Strengths

- Preserves original template, bounded extension and final observation gate.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Archive lacks adjacent assets; example resolves published robodojo-mahjong NPZ by actual digest to archived names. Missing enabled_collision_bounds.json is substituted only with explicit synthetic bounds; real runtime requires actual asset data.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/mahjong-topple-tile/0.1.0/example.py
python -B -O skills/sim/mahjong-topple-tile/0.1.0/example.py
```
