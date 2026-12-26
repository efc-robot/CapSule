# EX001 right-arm transfer sequence

[中文](SKILL.md)

Experimental right-arm version. Hardware unverified. See the [manifest](skill.yaml) for requirements and evidence.

Call `call(obj, offset, finger)` with cup or plush, a metric XYZ grasp correction and simulated finger radians. Returns eight steps from pregrasp through retreat. Unknown objects raise ValueError. Never send simulated finger values directly to the SDK.

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
