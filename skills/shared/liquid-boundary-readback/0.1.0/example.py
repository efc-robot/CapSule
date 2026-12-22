"""Audit synthetic recorded step identities and finite particle coordinates."""
import json
import numpy as np
from skill import call


def main():
    data = dict(step_idx=np.array([10,20]), fluid_step_idx=np.array([5,20,30]),
                fluid_names=["water"], fluid_0_particles=np.zeros((3,2,3)))
    result = call(data,20)
    if result != dict(step=20,rigid_row=1,fluid_row=1,fluid_names=["water"],
                      fluid_velocity_recorded=False,reward_history_recorded=False,
                      full_original_state_proven=False):
        raise ValueError("boundary flags mismatch")
    extra = call(dict(data, fluid_0_velocities=np.zeros((3,2,3)),task_reward_history=[0,1]),20)
    if not (extra["fluid_velocity_recorded"] and extra["reward_history_recorded"]
            and not extra["full_original_state_proven"]):
        raise ValueError("recorded presence flags mismatch")
    invalid = data["fluid_0_particles"].copy()
    invalid[1,0,0]=float("nan")
    failures = [
        ("step_idx: step 20 has 2 matches",dict(data,step_idx=[20,20])),
        ("fluid_step_idx: step 20 has 0 matches",dict(data,fluid_step_idx=[5,10,30])),
        ("Fluid identity missing or duplicated",dict(data,fluid_names=[])),
        ("fluid_0_particles: invalid particle data",dict(data,fluid_0_particles=np.zeros((3,0,3)))),
        ("fluid_0_particles: nonfinite particle boundary",dict(data,fluid_0_particles=invalid)),
    ]
    rejected=[]
    for expected,packet in failures:
        try:
            call(packet,20)
        except ValueError as exc:
            if not str(exc).startswith(expected):
                raise RuntimeError("unexpected rejection") from exc
            rejected.append(str(exc))
        else:
            raise ValueError("invalid snapshot accepted")
    print(json.dumps(dict(passed=True, boundary=result, with_optional_records=extra,rejected=rejected)))


if __name__ == "__main__":
    main()
