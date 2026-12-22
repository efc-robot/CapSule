# ex00165-sdk-status 0.1.0

[中文](SKILL.md)

Inspect bound session and generation

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.status`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- call(owner) takes no extra arguments; status request omits session.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- SolClient already stores session/generation, both must equal status reply.

## Results and exit conditions

- Returns service status dict: mode,session,state,elapsed_s,motor_api,active_request,requested_work,motion_locked,generation; state contains recording, fault, identity and control data depending on idle/busy state. elapsed_s is service elapsed seconds.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Changed session or generation raises stale client; no automatic rebinding or health inference.

## Offline coverage

- Synthetic owner mode, generation [1,2], motor_api=true; status omits session, actual client rejects changed generation with stale client.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Actual generation changes, status completeness, service health and device state.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-status/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-status/0.1.0/example.py
```
