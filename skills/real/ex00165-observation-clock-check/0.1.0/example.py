"""Exercise the pinned Readback timestamp gate without camera or SDK modules."""
import json
from skill import call

STREAMS = ("head","depth","left","right","left_arm","right_arm","left_grip","right_grip")
IDENTITY = "CONFIGURE_DEVICE_SERIAL"


def main():
    gate = call()
    stamps = {key: 10. + index * .005 for index, key in enumerate(STREAMS)}
    if gate.check(IDENTITY, True, stamps, 10.1, True) is not None or gate.fault:
        raise ValueError("Fresh clock rejected")
    later = {key: value + .1 for key,value in stamps.items()}
    gate.check(IDENTITY, True, later, 10.2, True)
    def deny(gate, stamp, now, expected, identity=IDENTITY):
        try:
            gate.check(identity, True, stamp, now, True)
        except ValueError as exc:
            if str(exc) != expected or not gate.fault:
                raise
            return str(exc)
        raise ValueError("Clock gate accepted invalid data")
    rejected = [
        deny(gate, later, 10.2, "repeated or regressing SDK frame"),
        deny(gate, {k:v+.1 for k,v in later.items()}, 10.3, "fault latched; reacquire after SDK revalidation"),
        deny(call(), stamps, 10.4, "stale or unsynchronized streams"),
        deny(call(), dict(stamps, head=10.2), 10.1, "stale or unsynchronized streams"),
        deny(call(), {k:v for k,v in stamps.items() if k!="head"},10.1,"missing SDK stream"),
        deny(call(), stamps, 10.1, "device, SDK mode or recorder unavailable", "wrong"),
    ]
    print(json.dumps(dict(passed=True, accepted_frames=2, streams=len(STREAMS), fault_latched=gate.fault,
                          rejected=rejected)))


if __name__ == "__main__":
    main()
