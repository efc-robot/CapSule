# ex00165-readback-observe 0.1.0

[中文](SKILL.md)

Read current session feedback

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.observe`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- Call call(owner) with no extra arguments.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- Original owner.checked() validates generation, identity and recording health; required joint values must be finite.

## Results and exit conditions

- Owner returns received_s (wall-clock receipt seconds), positions (six named joints per arm, two arm_gripper values in rad, lift_joint m; 15 total), sdk_reported_mode string, source_timestamp_verified=False. Owner may report UNSET when no controller is configured.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Original owner latches feedback faults; client propagates refusal.

## Offline coverage

- Synthetic 15 positions, lift=.5, UNSET, source_timestamp_verified=false; observe/session request checked; simulated invalid feedback refusal.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Actual acquisition timestamps and independent encoder/TF agreement.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-readback-observe/0.1.0/example.py
python -B -O skills/real/ex00165-readback-observe/0.1.0/example.py
```
