# toast-screened-start-check 0.1.0

[中文](SKILL.md)

Screened trajectory start consistency

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/toast/screened_motion_v82.py) (`validate_replay`) · [Evidence](evidence/validation.json)

## Inputs and units

- current, screened six joint angles rad; result planner dict status, position (N×6 rad).

## Preconditions

- status='Success', current/screened shape=(6,), 1≤N≤1400 trajectory, all finite.

## Results and exit conditions

- drift=max(abs(current−screened)), first=max(abs(trajectory[0]−current)); returns (drift,first) rad, drift≤.001 and first≤.05.

## Failure modes

- RuntimeError live_screen_replay_invalid or live_screen_replay_start_mismatch; malformed types may propagate NumPy errors.

## Offline coverage

- current=.001, screened=0, first .02 returns .001/.019; drift .0011, first .051 and Failed reject.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual planning, collision, dynamic tracking and task.

## Strengths

- Explicit shape/finite and start error checks.

## Limitations

- Initial compatibility only; no later joint, swept or physical safety proof.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/toast-screened-start-check/0.1.0/example.py
python -B -O skills/sim/toast-screened-start-check/0.1.0/example.py
```
