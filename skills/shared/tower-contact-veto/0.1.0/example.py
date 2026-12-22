"""Aggregate supplied contact records without perceptual or motion dependencies."""
import json
from skill import call


def main():
    contact={"status":"adjust","reason":"short_capture","coverage":.2}
    outcome=call({"left":{"contact":contact},"right":{}})
    if outcome != {"adjust":["left"],"arms":{"left":contact,"right":{"status":"unknown"}}}:
        raise ValueError("veto summary mismatch")
    no_adjust=call({"left":{"contact":{"status":"no_veto"}},"right":{}})
    if no_adjust["adjust"] or no_adjust["arms"]["right"]["status"]!="unknown":
        raise ValueError("unknown side lost")
    try:
        call({"left":{"contact":{}}})
    except KeyError as exc:
        if exc.args!=("status",):
            raise
        rejected=exc.args[0]
    else:
        raise ValueError("missing contact status unexpectedly accepted")
    print(json.dumps(dict(passed=True, flagged=outcome,no_adjust=no_adjust,missing_status=rejected)))


if __name__ == "__main__":
    main()
