# EX001 tabletop simulation dispatch

[中文](SKILL.md)

Experimental right-arm version. Hardware unverified. See the [manifest](skill.yaml) for requirements and evidence.

Call `call(task, ctx)` with Table1000 skills() and solver(). The context implements prepare(plan) for approach and simulation parameters, confirm(stage, result) for feedback, and verify(plan) for goal checks. Each must return True. Incomplete displacement or failed feedback raises. Returns completed stages.

orange-bottle-push, pink-cup-transfer, plush-carrot-transfer

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
