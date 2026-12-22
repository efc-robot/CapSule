# isaac-depth-image 0.1.0

[中文](SKILL.md)

Metric depth greyscale image

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/sim/isaaclab/cameras.py) (`depth_image`) · [Evidence](evidence/validation.json)

## Inputs and units

- depth is H×W numeric depth (m, camera depth); far display far limit (m, default 2).

## Preconditions

- Caller supplies 2D array and finite positive far; no explicit far/shape validation.

## Results and exit conditions

- For depth>0 grey=255−clip(depth/far,0,1)×200, otherwise 0; cast to uint8 truncates, repeat 3 channels yielding H×W×3.

## Failure modes

- Nonpositive depth black, beyond far saturates 55; malformed shape/type may raise NumPy errors; invalid far/NaN have no guaranteed physical meaning.

## Offline coverage

- Synthetic [[0,.5,1],[2,3,-1]] m gives [[0,205,155],[55,55,0]], equal channels; far=1, .5/1 gives 155/55.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual depth acquisition, calibration and metric accuracy.

## Strengths

- Extracted NumPy display mapping needs no Isaac.

## Limitations

- 8-bit visualization cannot recover exact depth; no camera-frame/occlusion check.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/isaac-depth-image/0.1.0/example.py
python -B -O skills/sim/isaac-depth-image/0.1.0/example.py
```
