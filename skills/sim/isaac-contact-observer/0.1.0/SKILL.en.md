# isaac-contact-observer 0.1.0

[中文](SKILL.md)

Contact-report intervals and normal impulse

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/sim/isaaclab/contacts.py) (`Contacts`) · [Evidence](evidence/validation.json)

## Inputs and units

- call(labels,watched,dt,device='cpu'): prim-path prefix→label mapping, watched label-prefix iterable, physics dt seconds, cpu or GPU device. Returns Contacts.

## Preconditions

- Host needs carb/omni.physx, CPU callback pxr.PhysicsSchemaTools; GPU needs omni.usd, UsdPhysics and SimulationManager. Environment 0 bodies, enables contact processing and subscribes report/step events.

## Results and exit conditions

- on_step advances seconds; label uses first matching prim prefix, retaining robot/object part names, table/ground whole. CPU filters either watched prefix; normal impulse sum abs(impulse·normal) in N·s; touch iff not LOST and min separation<.0005 m; sorted label pair intervals start/end seconds, phase, max_penetration_m, surface_contacts keyed collider pair with points/normals/impulses/separation.
- GPU detailed contact tensors give forces/positions/distances/counts/starts, abs(force)×dt impulse; intervals() open end=None; take_impulses() returns and clears totals; observe_impulses is nonconsuming temporary observer; close drops subscriptions, clear resets intervals/impulses/surfaces/clock.

## Failure modes

- Unwatched pair ignored, separated/LOST closes interval; host/callback/malformed data errors propagate, no comprehensive input validation.

## Offline coverage

- Mock CPU subscriptions, t=.01 report −.002 m, t=.02 separation .001 m, interval [.01,.02], max penetration .002 m, impulse 4 N·s; unwatched ignored, read clears totals.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual CPU/GPU reports, tensor branch and multi-collider behavior.

## Strengths

- Keeps intervals, separation and impulse with a distinct touch threshold.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Label-pair aggregation, actual contact coverage/physics and GPU need host evidence.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/isaac-contact-observer/0.1.0/example.py
python -B -O skills/sim/isaac-contact-observer/0.1.0/example.py
```
