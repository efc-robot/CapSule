"""Frozen upright push. Offsets use the calibrated fingertip frame."""


def call():
    return dict(
        object="bottle",
        arm="right",
        goal_delta_m=[0, -0.08],
        tip_offset_m=[0.022, 0.067, 0.033],
        stop_offset_m=[0.022, 0.057, 0.033],
        speed_m_s=0.105,
        clearance_m=0.065,
        retract_y_m=0.040,
        steps=[("push", dict(direction=[0, -1, 0], distance=0.08))],
    )
