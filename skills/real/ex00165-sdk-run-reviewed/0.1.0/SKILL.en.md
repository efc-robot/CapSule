# ex00165-sdk-run-reviewed 0.1.0

[中文](SKILL.md)

Submit a reviewed stage receipt

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.run`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- receipt has id and sha256 from prepare/preflight; forwards op=run,id=receipt['id'],sha256=receipt['sha256'],session.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- Owner requires same session, no prior result file, valid reviewed plan and matching digest, still-valid scene state; issue once.

## Results and exit conditions

- Owner first persists pending, starts one worker then returns {id,accepted:true,verified:false}; query result afterward, accepted does not establish motion outcome.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Missing receipt fields raise KeyError; prior submission, wrong digest or expired review refuses. After disconnect reconnect and query result without resubmission.

## Offline coverage

- Synthetic receipt returns accepted=true, verified=false; explicit duplicate request gets stub already submitted refusal, no implicit retry.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Actual worker, review digest, execution, disconnect recovery or physical result.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-run-reviewed/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-run-reviewed/0.1.0/example.py
```
