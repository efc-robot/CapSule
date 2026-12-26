"""Right-arm pick and place, in metres. Finger references are simulator coordinates."""


from math import isfinite


def call(obj, offset, finger):
    if obj not in ("cup", "plush"):
        raise ValueError("unsupported transfer object")
    point = list(offset)
    if len(point) != 3 or any(type(x) not in (int, float) or not isfinite(x) for x in [*point, finger]):
        raise ValueError("expected three finite offsets and a simulation finger angle")
    return dict(
        object=obj,
        arm="right",
        grasp_offset_m=point,
        sim_open_rad=0.46,
        sim_close_rad=finger,
        goal_delta_m=[0, 0.065],
        steps=[
            ("open", None),
            ("descend", [0, 0, -0.105]),
            ("close", None),
            ("lift", [0, 0, 0.075]),
            ("transfer", [0, 0.065, 0]),
            ("lower", [0, 0, -0.070]),
            ("release", None),
            ("retreat", [0, 0, 0.105]),
        ],
    )
