# ex00165-sdk-release 0.1.0

[中文](SKILL.md)

Release an idle never-armed owner

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.release_unarmed`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- call(owner) takes no extra arguments; op=release.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- Original service requires no busy stage, motion.used=False, take=None, controller=None, no fault, passing owner.checked() and observed mode UNSET.

## Results and exit conditions

- Service returns {'exiting':True}, sets release_requested, and journals passive_client_exit; no physical-stop confirmation.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Non-idle/armed owner rejects with not an idle never-armed session; an already set mode rejects with SDK mode set.

## Offline coverage

- Synthetic recording and armed states each refuse; idle never-armed reply exiting=true, release/session checked.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Process exit, physical mode/recording state and stopping.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-release/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-release/0.1.0/example.py
```
