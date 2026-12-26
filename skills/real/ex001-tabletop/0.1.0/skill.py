"""Submit one supervised, independently reviewed stage. Never retry an uncertain write."""

from math import isfinite
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[3]
TASKS = {"orange-bottle-push", "pink-cup-transfer", "plush-carrot-transfer"}


def _skill(environment, name):
    return run_path(str(ROOT / environment / name / "0.1.0/skill.py"))["call"]


def measured_start(owner):
    message = _skill("real", "ex00165-sdk-read")(owner, "state.get_all_joint_states")[
        "data"
    ]
    names = message["name"]
    if len(set(names)) != len(names):
        raise ValueError("ambiguous joint names")
    values = dict(zip(names, message["position"], strict=True))
    order = [f"{side}_arm_joint{i}" for side in ("left", "right") for i in range(1, 7)]
    order.extend(
        [
            "left_arm_gripper",
            "right_arm_gripper",
            "lift_joint",
            "head_pitch_joint",
            "head_yaw_joint",
        ]
    )
    if any(
        k not in values
        or type(values[k]) not in (int, float)
        or not isfinite(values[k])
        for k in order
    ):
        raise ValueError("incomplete or invalid SDK state")
    return [values[k] for k in order]


def call(task, owner, planner, *, review, submit=False):
    if task not in TASKS:
        raise ValueError("unknown tabletop task")
    plan = _skill("shared", "ex001-" + task)()
    # Simulation joint references have no calibrated hardware interpretation.
    plan.pop("sim_open_rad", None)
    plan.pop("sim_close_rad", None)
    observation = _skill("real", "ex00165-readback-observe")(owner)
    # The site planner checks progress, health and geometry against fresh feedback.
    positions = measured_start(owner)
    stage, command = planner.next_stage(plan, observation, tuple(positions))
    if stage not in {"approach", *(label for label, _ in plan["steps"])}:
        raise ValueError("unknown stage")
    if command.get("side") != "right" or command.get("kind") not in (
        "trajectory",
        "grip",
    ):
        raise ValueError("expected one right-arm stage")
    expected = "grip" if stage in ("open", "close", "release") else "trajectory"
    if command["kind"] != expected:
        raise ValueError("command and stage disagree")
    if submit is not True:
        return dict(stage=stage, outcome="preview")
    if planner.check_observation(observation, stage) is not True:
        raise RuntimeError("fresh unobstructed observation required")
    receipt = _skill("real", "ex00165-motion-guard")(
        owner, command, source_positions=positions, review=review
    )
    key = receipt["id"]
    if not isinstance(key, str) or not key or not receipt.get("sha256"):
        raise ValueError("invalid review receipt")
    # Persist the id before submission so a lost reply can be reconciled by id.
    if planner.reserve(stage, key) is not True:
        raise RuntimeError("stage not reserved")
    reply = _skill("real", "ex00165-sdk-run-reviewed")(owner, receipt)
    if reply.get("accepted") is not True or reply.get("id") != key:
        raise RuntimeError(f"uncertain submission, query result for {key}")
    return lookup(owner, key)


def lookup(owner, key):
    """Read-only reconciliation. Only a verified command can go to task validation."""
    result = _skill("real", "ex00165-sdk-result")(owner, key)
    return dict(receipt_id=key, outcome=result["outcome"], result=result)
