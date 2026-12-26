"""Run a pinned L3 plan with the Table1000 skills and a scene adapter."""

from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[3]
TASKS = {"orange-bottle-push", "pink-cup-transfer", "plush-carrot-transfer"}


def _skill(environment, name):
    return run_path(str(ROOT / environment / name / "0.1.0/skill.py"))["call"]


def call(task, ctx):
    if task not in TASKS:
        raise ValueError("unknown tabletop task")
    plan = _skill("shared", "ex001-" + task)()
    if ctx.prepare(plan) is not True:
        raise RuntimeError("scene or approach rejected")
    arm = plan["arm"]
    completed = []
    for stage, args in plan["steps"]:
        if stage == "push":
            result = _skill("sim", "sim-push-object")(
                ctx, plan["object"], arm=arm, **args
            )
        elif stage in ("open", "release", "close"):
            action = "close" if stage == "close" else "open"
            result = _skill("sim", f"sim-{action}-gripper")(ctx, arm)
        else:
            result = _skill("sim", "sim-tcp-world-displacement")(ctx, arm, *args)
            if result != 1.0:
                raise RuntimeError(f"incomplete displacement at {stage}")
        if result is False or ctx.confirm(stage, result) is not True:
            raise RuntimeError(f"unconfirmed stage {stage}")
        completed.append(stage)
    if ctx.verify(plan) is not True:
        raise RuntimeError("goal unverified")
    return dict(environment="sim", task=task, completed=completed)
