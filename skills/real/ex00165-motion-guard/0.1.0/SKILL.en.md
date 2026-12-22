# ex00165-motion-guard 0.1.0

[中文](SKILL.md)

Review and preflight a candidate control stage

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.prepare`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- command is a fixed kind defined by sdk65_motion.check_shape; source_positions contains 17 measurements in service order (left 6, right 6, two jaw angles in rad, lift m, head pitch/yaw rad); review(plan) returns independent evidence.

- Exact command keys: home/sdk/joint_mode only kind; home_exit kind,side; lift kind,meters; head kind,degrees (pitch,yaw); grip kind,side,radians,accepted (pair); trajectory kind,side,samples,period_s,grip_ranges (one bounds pair per arm). side is left/right/both. Owner reviews the 17-axis feedback; prepare itself only converts source_positions to list.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- Status recording healthy and motion unlocked; command supports home_exit/home/sdk/joint_mode/lift/head/grip/trajectory. Lift meters in [0,.78], head two degrees values, grip radians [0,.80] and accepted bounds [-.02,.87]; trajectory 2..2000 12-axis rows, period_s .025..05, active margin .03 rad, increments≤period×.30, idle arm fixed.
- review returns current plan_sha256, wall (seconds, issued≤wall≤now and age≤3 s), checks (identity,fresh_scene,stationary,health,isolation,estop_supervision,controller_generation,no_pending_targets,swept_volume,cables,payload, all true), and nonempty geometry/health/clearance/controller dicts. Owner checks additional kind-specific conditions (e.g. empty_jaws for lift).

## Results and exit conditions

- Creates plan with 15 s expiry, evidence and review proof; writes three directories with O_EXCL/O_NOFOLLOW and mode 0600. Preflight returns receipt{id,kind,sha256,expires} and digest must match. prepare does not call run.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Recording/health, command shape, plan digest, incomplete/stale review, evidence mapping, file or receipt failures stop preparation; a failure after writes may leave artifacts.

## Offline coverage

- Synthetic lift=.5 m produces three in-memory review artifacts and receipt expires=115; lift=.79, empty checks and motion_locked refuse, no run submission.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Physical protection, independent real review, actual file permissions and owner preflight.

## Strengths

- Actual client checks command shape, evidence digest and freshness; review separated from submission.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.
- Synthetic review contents only establish client-side validation/delegation structure.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-motion-guard/0.1.0/example.py
python -B -O skills/real/ex00165-motion-guard/0.1.0/example.py
```
