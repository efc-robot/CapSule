"""Bind public session entry to a synthetic owner without opening a socket."""
import json
from pathlib import Path
import sys
from skill import call

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
try:
    from scripts.sdk65_offline_fixture import Transport, fixture_imports, SOURCE_ROOT, IDENTITY, reject
finally:
    sys.path.pop(0)


def main():
    transport = Transport()
    with fixture_imports(transport):
        try:
            call("synthetic-runtime", source_root=SOURCE_ROOT, expected_serial="CONFIGURE_DEVICE_SERIAL")
        except ValueError as exc:
            unconfigured = str(exc)
        else:
            raise ValueError("Placeholder identity accepted")
        wrong = reject(lambda: call("synthetic-runtime", source_root=SOURCE_ROOT, expected_serial="wrong"),
                       "Owner client configured identity mismatch")
        if transport.calls:
            raise ValueError("Identity rejection contacted synthetic owner")
        owner = call("synthetic-runtime", source_root=SOURCE_ROOT, expected_serial=IDENTITY)
        if owner.session != transport.session or owner.generation != [1, 2]:
            raise ValueError("Session fields differ")
        transport.force_error = "no reply"
        rejected = reject(lambda: call("synthetic-runtime", source_root=SOURCE_ROOT,
                                       expected_serial=IDENTITY), "no reply")
    print(json.dumps(dict(passed=True, session=owner.session, generation=owner.generation,
                          rejected=[unconfigured, wrong, rejected])))


if __name__ == "__main__":
    main()
