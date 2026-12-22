# ex00165-sdk-read 0.1.0

[中文](SKILL.md)

Read a registered SDK API

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.read`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- method is a service.name string, e.g. state.get_all_joint_states; selected API defines units and data.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- Server registry must contain method with route=read, owner.checked() passes; original API timeout 1.5 s.

## Results and exit conditions

- Forwards op=read,method,session. Ordinary result has received (receipt seconds) and data; large JSON or protobuf returns encoding, path, sha256, bytes; camera returns a file reference and stamp/received/frame/format/payload_start (depth PNG offset).

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Owner rejects uninstalled/non-read APIs; camera age or encoding failures also reject.

## Offline coverage

- Synthetic state.get_all_joint_states returns lift_joint=.5, checks method/session; simulated homing refusal.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Installed read registry, API payloads and blob files.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-read/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-read/0.1.0/example.py
```
