# ex00185-pen-label-error 0.1.0

[中文](SKILL.md)

Offline pixel-label error

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/85-real-pen/offline_visual_servo85.py) (`pixel_error`) · [Evidence](evidence/validation.json)

## Inputs and units

- x mapping: target_center_px (if truthy), otherwise nonempty top_manual pixel points averaged; gripper_center_px; image_size=[w,h] (default 640×480 px). Original image u/v coordinates, pixels.

## Preconditions

- Caller supplies finite numeric labels in one image with positive w,h; original entry does not explicitly validate all numbers.

## Results and exit conditions

- Returns target_center_px, gripper_center_px, error_u_px=target_u−grip_u, error_v_px, error_norm_px=hypot, error_u_normalized=du/w, error_v_normalized=dv/h; no base-frame displacement.

## Failure modes

- Zero width/height or empty centroid points cause ZeroDivisionError; missing keys/types can raise KeyError/TypeError/ValueError. NaN/Inf are not explicitly rejected.

## Offline coverage

- Synthetic target [330,232] and grip [320,240] yield (10,-8) px, norm 12.806248474865697, normalized (0.015625,-0.0166667); centroid fallback [10,8] yields zero error; zero width raises.

## Untested scope

- Actual calibration/segmentation, depth and hand-eye mapping, timestamp association and grasp/place control.

## Strengths

- Direct pixel residual/normalization suitable for offline manual labels.

## Limitations

- No angle or physical scale estimation; limited input validation, not a site motion command.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00185-pen-label-error/0.1.0/example.py
python -B -O skills/real/ex00185-pen-label-error/0.1.0/example.py
```
