# ex00185-wrist-observation 0.1.0

[中文](SKILL.md)

Intersect wrist optical rays with work plane

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/85-real-scan/wrist85.py) (`project`) · [Evidence](evidence/validation.json)

## Inputs and units

- cam is a 4×4 optical-to-reference (original task base) transform, translation m; pixels N×2 pixel array; K 3×3 intrinsics, D OpenCV distortion, cf plane z-over-xy coefficients, h target plane intercept m.

## Preconditions

- Valid floating-point pixels, calibration, rotation and plane; n=[-cf[0],-cf[1],1], target plane n·X=h, cf[2] is unused by this entry.

## Results and exit conditions

- After undistortPoints construct optical ray [x,y,1], rotate to reference frame, t=cam[:3,3], return N×3 metre array t+vec*(h−n·t)/(vec·n).

## Failure modes

- Extracted local entry raises ValueError for abs(vec·n)<1e-10; OpenCV shape/type errors propagate.

## Offline coverage

- Synthetic K, zero distortion, identity transform and h=.5 plane; two pixels yield [0,0,.5] and [.05,-.1,.5] m; rotated parallel centre ray rejects.

## Untested scope

- Physical wrist imaging, hand-eye calibration, table height, object geometry and motion.

## Strengths

- Parameterized extraction of original project formula avoids archive top-level file reads and image writes.

## Limitations

- Intersection only; does not fully validate finiteness, rotation orthogonality or intersections in front of the camera; caller supplies calibration.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00185-wrist-observation/0.1.0/example.py
python -B -O skills/real/ex00185-wrist-observation/0.1.0/example.py
```
