"""Detect the two sides of a synthetic 40 mm rectangle in a rectified image."""
import json
import math
import numpy as np
from skill import call


def main():
    image = np.full((200,240,3),20,np.uint8)
    image[30:170,80:160] = 180
    result = call(image,.5,60.)
    if result is None or not (abs(result.across_mm)<1. and abs(result.yaw_deg)<1.
            and abs(result.width_mm-40.)<1. and abs(result.shared_mm-70.)<2.
            and max(map(abs,result.midpoint_mm))<1.
            and math.isclose(math.hypot(*result.normal),1.,abs_tol=1e-6)
            and result.normal[0]>.99):
        raise ValueError("rectangle edges outside numeric tolerance")
    if call(np.full_like(image,20),.5,60.) is not None or call(image,.5,30.) is not None:
        raise ValueError("blank or too-wide rectangle unexpectedly accepted")
    try:
        call(image,0.,60.)
    except ValueError as exc:
        if str(exc)!="Expected positive image scale and jaw span":
            raise
        rejected=str(exc)
    else:
        raise ValueError("zero scale accepted")
    print(json.dumps(dict(passed=True, across_mm=round(result.across_mm,4),
                          yaw_deg=round(result.yaw_deg,4),width_mm=round(result.width_mm,4),
                          shared_mm=round(result.shared_mm,4),
                          midpoint_mm=[round(v,4) for v in result.midpoint_mm],
                          normal=[round(v,6) for v in result.normal],
                          blank=None, too_wide=None,rejected=rejected)))


if __name__ == "__main__":
    main()
