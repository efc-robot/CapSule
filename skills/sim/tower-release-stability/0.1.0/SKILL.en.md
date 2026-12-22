# tower-release-stability 0.1.0

[中文](SKILL.md)

Post-release sample stability

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/support_release.py) (`stability_report`) · [Evidence](evidence/validation.json)

## Inputs and units

- stability_report(samples,position_limit=.002,angle_limit_deg=2.); samples world xyz(m),wxyz poses, bounds m/degrees.

## Preconditions

- At least three samples for stability; caller supplies valid finite arrays/quaternions; no sample clock check.

## Results and exit conditions

- First sample reference, max translation norm dp and max rotation relative to first dq, return stable=(dp≤limit and dq≤limit),position_change_m,angle_change_deg,scope.

## Failure modes

- Fewer than3 returns stable=false,reason; over-limit stable=false; invalid quaternion/shape errors propagate.

## Offline coverage

- Three samples with .002m upper boundary pass, .003m fails, two samples insufficient false.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts/collision, sensing and native task loop remain untested.
- Actual post-release timing, contact, support and long-term stability.

## Strengths

- Explicit translation and rotation thresholds, rejects insufficient samples.

## Limitations

- Finite sampled first-frame change only; no support-force, velocity or whole-task proof.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. Examples use synthetic data or local mock hosts with explicit checks in both normal and optimized Python.

```sh
python -B skills/sim/tower-release-stability/0.1.0/example.py
python -B -O skills/sim/tower-release-stability/0.1.0/example.py
```
