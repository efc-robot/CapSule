# ex00165-sdk-rgbd 0.1.0

[中文](SKILL.md)

Read synchronized camera references

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.rgbd`) · [Evidence](evidence/validation.json)

## Inputs and units

- owner: bound SolClient (or equivalent contract object), whose _call attaches session, calls the local owner service and returns answer['result']; this package delegates its named method.
- call(owner) takes no extra arguments, op=rgbd; original owner captures head, depth, left, right.

## Preconditions

- Live use requires a compatible supervised single local owner session; the client creates no vendor SDK, retry or heartbeat.
- owner.checked() passes; camera stamp seconds, age at receipt 0..0.30 s, four-stream skew≤0.10 s and oldest age≤0.30 s. Depth is 16-bit PNG, RGB JPEG.

## Results and exit conditions

- Returns four stream file references path/sha256/bytes, stamp, received, frame, format, payload_start and skew_s. Client does not decode frames or transform coordinates.

## Failure modes

- False answer['ok'] raises original client Fault (RuntimeError); transport/field errors propagate. The delegating adapter adds no service-side checks.
- Unsynchronized/stale capture, malformed JPEG/depth PNG and read errors reject at the owner.

## Offline coverage

- Synthetic four-stream references and skew_s=0, request checked; simulated unsynchronized RGB-D refusal.

## Untested scope

- Real SDK, Unix socket, server implementation, station identity, recording, feedback and motion.
- Actual exposure synchronization, image bytes/depth, calibration and payload integrity.

## Strengths

- Reuses the specific owner method and session protocol without direct vendor API access.

## Limitations

- Offline example uses the actual digest-pinned archived client and an in-memory transport stub; owner refusals are stub replies, actual owner/SDK are not run.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-sdk-rgbd/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-rgbd/0.1.0/example.py
```
