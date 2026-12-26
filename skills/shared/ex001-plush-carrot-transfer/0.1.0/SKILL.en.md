# EX001 Move a plush carrot 65 mm along +Y

[中文](SKILL.md)

Experimental right-arm version. Hardware unverified. See the [manifest](skill.yaml) for requirements and evidence.

Run from the repository root. Returns a new metric plan. Offsets are relative to the calibrated grasp template. Finger values are simulator references only. The adapter must reject unsuitable poses or unreachable targets.

```python
from runpy import run_path
plan = run_path("skills/shared/ex001-plush-carrot-transfer/0.1.0/skill.py")["call"]()
print(plan["steps"])
```

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
