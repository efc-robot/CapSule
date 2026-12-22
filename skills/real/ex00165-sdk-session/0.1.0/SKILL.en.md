# ex00165-sdk-session 0.1.0

[中文](SKILL.md)

Bind an existing single-owner session

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient`) · [Evidence](evidence/validation.json)

## Inputs and units

- call(runtime_dir,*,source_root,expected_serial): existing private runtime directory (sdk.sock), source_root containing sdk65_sol_client.py and dependencies, and expected local device identity string.

## Preconditions

- expected_serial nonempty and not CONFIGURE_ prefixed; source_root exists, client public digest matches manifest, module SERIAL matches expected_serial, status mode=owner, state.serial matches and motor_api=True. Requires matching local calibration and existing service.

## Results and exit conditions

- Constructs and returns SolClient with root, session, generation; constructor only calls status and does not create vendor SDK. Later status checks session/generation.

## Failure modes

- Configuration ValueError, digest ValueError, identity RuntimeError, service Fault or file/import/transport error; public identity is a placeholder and actual calibration.json is absent, requiring separate site setup.

## Offline coverage

- Actual client with stub import configuration/transport binds synthetic-session, generation [1,2]; placeholder, wrong identity and no reply reject, identity rejection issues no request.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Approved site configuration, actual source binding/calibration and owner process lifecycle.

## Strengths

- Digest and identity checks at binding, avoids creating a duplicate SDK connection.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.
- Example substitutes synthetic runtime identity and missing calibration, no socket created.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-session/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-session/0.1.0/example.py
```
