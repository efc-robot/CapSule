# ex00185-home-check 0.1.0

[中文](SKILL.md)

Pre-home check (selected startcheck only)

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/85-real-scan/native_home85.py) (`startcheck`) · [Evidence](evidence/validation.json)

## Inputs and units

- call(*,guard,bus,r,obs,expected,counts) binds the archived function's globals explicitly. guard() and bus() are site checks; r.system.get_static_info(timeout=2).device_sn; obs() returns joints and lift_m; expected maps joint names to radians; counts maps stream frame counts.

## Preconditions

- First guard and bus; identity equals the public source placeholder CONFIGURE_DEVICE_SERIAL; every expected joint difference <.005 rad; abs(lift_m−.5)<.002 m; both jaws abs(q)<.02 rad; min(counts)>10.

## Results and exit conditions

- Calls guard again and returns None. Adapter compiles only digest-pinned startcheck, bypassing archived top-level mode switch/homing; source asserts remain active under -O.

## Failure modes

- Original predicate failures raise AssertionError; missing keys, empty counts, callback or SDK errors propagate.

## Offline coverage

- Mock r/readback/guard/bus, success callback order guard,bus,guard; count 10 and joint deviation refuse, no mode switch or homing.

## Untested scope

- Actual guard/bus implementation, device identity, acquisition/recording health and homing; full archived script.

## Strengths

- Reuses the precise gate while avoiding top-level hardware operations.

## Limitations

- Public source has a fixed placeholder identity; direct import is unsuitable as a live homing tool. Real identity and all callbacks need separate reviewed adaptation. This entry does not home.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00185-home-check/0.1.0/example.py
python -B -O skills/real/ex00185-home-check/0.1.0/example.py
```
