"""Evaluate image-plane label offsets and centroid fallback from synthetic labels."""
import json
import math
from skill import call


def main():
    direct=call(dict(target_center_px=[330,232], gripper_center_px=[320,240], image_size=[640,480]))
    centroid=call(dict(top_manual=[[8,6],[12,10]],gripper_center_px=[10,8]))
    if (direct["error_u_px"]!=10 or direct["error_v_px"]!=-8
            or not math.isclose(direct["error_norm_px"],math.hypot(10,8))
            or direct["error_u_normalized"]!=10/640 or direct["error_v_normalized"]!=-8/480
            or centroid["target_center_px"]!=[10.,8.] or centroid["error_norm_px"]!=0):
        raise ValueError("Pixel error differs")
    try:
        call(dict(target_center_px=[1,1],gripper_center_px=[0,0],image_size=[0,480]))
    except ZeroDivisionError:
        rejected="ZeroDivisionError"
    else:
        raise ValueError("Zero width did not raise")
    print(json.dumps(dict(passed=True, direct=direct, centroid=centroid, rejected=rejected)))


if __name__ == "__main__":
    main()
