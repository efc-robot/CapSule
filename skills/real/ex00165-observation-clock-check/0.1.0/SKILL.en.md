# ex00165-observation-clock-check 0.1.0

[中文](SKILL.md)

Eight-stream timestamp and latch gate

`partial` · `offline-verified` · `offline-synthetic-example`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk_observation.py) (`Readback`) · [Evidence](evidence/validation.json)

## Inputs and units

- call() constructs Readback; instance check(serial,mode_ok,stamps,now,recording,*,max_age=.30,max_skew=.10). serial must match the archived configured placeholder; mode_ok and recording must be True.
- stamps has exactly head,depth,left,right,left_arm,right_arm,left_grip,right_grip; all stamps and now share the SDK clock, in seconds.

## Preconditions

- All times finite, source times >0; max(stamps)≤now, age≤max_age, spread≤max_skew; after first frame each stream strictly exceeds previous.

## Results and exit conditions

- Success returns None, previous stores eight NumPy values and fault=False; check sets fault=True at entry and latches on failure, requiring a fresh instance after SDK revalidation.

## Failure modes

- ObservationFault (ValueError) distinguishes device/mode/recorder, missing streams, invalid time, stale/skew, repeated/regressing and latched faults; malformed types may raise type errors.

## Offline coverage

- Two synthetic eight-stream frames pass; repeated, subsequent frame after latch, age 0.4 s, future, missing stream and wrong identity are rejected.

## Untested scope

- Real SDK clocks, device binding, acquisition, physical synchronization, camera calibration and control.

## Strengths

- Per-stream strict increase and latched faults; isolated computation does not load archived robot calibration.

## Limitations

- Adapter loads only pinned SERIAL/STREAMS/ObservationFault/Readback definitions, avoiding missing robot/vision calibration; source identity is a placeholder, real station requires separately configured and verified identity.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-observation-clock-check/0.1.0/example.py
python -B -O skills/real/ex00165-observation-clock-check/0.1.0/example.py
```
