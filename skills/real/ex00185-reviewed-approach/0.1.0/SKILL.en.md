# ex00185-reviewed-approach 0.1.0

[中文](SKILL.md)

Review full candidate path before executor callback

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/85-real-scan/whole85.py) (`run_approach`) · [Evidence](evidence/validation.json)

## Inputs and units

- start is six left-arm joints rad, targets a list of six-axis rad waypoints, right six fixed right-arm joints rad; review(rows,period) and execute_checked(rows,period) are caller callbacks.

## Preconditions

- Finite path shape=(len(targets)+1,6), strict axis bounds [-.02,0,-2.1,-.02,-.15,-.02] and [.3,2.2,0,1.1,.05,.25]; max adjacent change≤.24 rad; original interpolator requires 2..20 nodes.
- Archived _execute_segment uses quintic interpolation, speed=.15 rad/s, period=.025 s; right arm fixed at every sample, left step≤.00375001 rad.

## Results and exit conditions

- One full path review(rows,period) must return exactly True; then one execute_checked(rows,period), returning its result (rows M×6 rad, period seconds).

## Failure modes

- ValueError bad shape/outside approach/unexpected node spacing/step or arm mismatch/path rejected, or interpolator/callback failures; rejected review prevents execution.

## Offline coverage

- Two synthetic nodes give 31 rows, period .025 s, max step .0037389037 rad, endpoint matches; false review and .4 rad node change reject, executor called once.

## Untested scope

- Actual swept-path collision, real right-arm hold, controller and SDK execution.

## Strengths

- Both archive and interpolator digests checked; whole path reviewed before executor callback.

## Limitations

- Adapter resolves the missing historical path to bundled sdk65_lean.py and uses original _execute_segment; host must establish review and execution, sample uses mocks.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00185-reviewed-approach/0.1.0/example.py
python -B -O skills/real/ex00185-reviewed-approach/0.1.0/example.py
```
