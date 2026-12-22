"""Invoke only the archive's startcheck function with in-memory callbacks."""
import json
from types import SimpleNamespace
from skill import call


def main():
    calls=[]
    joints={"left_arm_joint1": .1, "left_arm_gripper": 0., "right_arm_gripper": 0.}
    r=SimpleNamespace(system=SimpleNamespace(get_static_info=lambda timeout: SimpleNamespace(
        device_sn="CONFIGURE_DEVICE_SERIAL")))
    def guard():
        calls.append("guard")
    def bus():
        calls.append("bus")
    def obs():
        return dict(joints=joints.copy(), lift_m=.5)
    args=dict(guard=guard,bus=bus,r=r,obs=obs,expected={"left_arm_joint1":.1},counts={"head":11,"left":11,"right":11})
    if call(**args) is not None or calls!=["guard","bus","guard"]:
        raise ValueError("Home check callback sequence differed")
    rejected=[]
    for bad in (dict(args,counts={"head":10}), dict(args,expected={"left_arm_joint1":.2})):
        calls.clear()
        try:
            call(**bad)
        except AssertionError:
            if calls!=["guard","bus"]:
                raise ValueError("Unexpected callback sequence on refusal")
            rejected.append("AssertionError")
        else:
            raise ValueError("Invalid home check accepted")
    print(json.dumps(dict(passed=True, accepted_callbacks=["guard","bus","guard"], rejected=rejected)))


if __name__ == "__main__":
    main()
