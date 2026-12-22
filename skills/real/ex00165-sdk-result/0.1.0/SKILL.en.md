# ex00165-sdk-result 0.1.0

[中文](SKILL.md)

Query an existing stage result

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.result`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- key: existing stage ID (service validates name format), query op=result,id=key.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- Result file exists, is not a symlink and belongs to the same session; after disconnect query prior ID.

## Results and exit conditions

- Returns stored service result dict (outcome=pending/verified/blocked_or_uncertain, session, digest/result or reason as stored). No run request.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Unknown ID, previous session or invalid ID rejected by service; pending is not terminal.

## Offline coverage

- Synthetic pending record returned with correct id/session; unknown request propagates, no run.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Result-file durability, completion/uncertain outcomes and disconnect recovery.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-result/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-result/0.1.0/example.py
```
