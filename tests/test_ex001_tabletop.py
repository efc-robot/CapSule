"""Contract tests use the original CapSule owner wrappers with a fake session."""

from pathlib import Path
from runpy import run_path
import unittest
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1] / "skills"
TASK = "pink-cup-transfer"


def load(env, name):
    return run_path(str(ROOT / env / ("ex001-" + name) / "0.1.0/skill.py"))


class Tabletop(unittest.TestCase):
    def setUp(self):
        self.real = load("real", "tabletop")
        self.owner, self.planner = Mock(), Mock()
        self.names = [
            f"{s}_arm_joint{i}" for s in ["left", "right"] for i in range(1, 7)
        ]
        self.names += [
            "left_arm_gripper",
            "right_arm_gripper",
            "lift_joint",
            "head_pitch_joint",
            "head_yaw_joint",
        ]
        self.owner.read.return_value = {
            "data": dict(name=self.names[::-1], position=list(range(17))[::-1])
        }
        self.planner.next_stage.return_value = (
            "approach",
            dict(kind="trajectory", side="right"),
        )
        self.owner.prepare.return_value = {"id": "one", "sha256": "fixture"}
        self.owner.run.return_value = dict(accepted=True, id="one")
        self.owner.result.return_value = dict(outcome="pending")
        self.planner.reserve.return_value = True
        self.planner.check_observation.return_value = True
        self.review = Mock()

    def run_stage(self, submit=True):
        return self.real["call"](
            TASK, self.owner, self.planner, review=self.review, submit=submit
        )

    def test_frozen(self):
        for task, offset, finger in [
            (TASK, [0, -0.008, 0.03], 0.03),
            ("plush-carrot-transfer", [-0.015, -0.005, 0.009], -0.06),
        ]:
            p = load("shared", task)["call"]()
            self.assertEqual(p["grasp_offset_m"], offset)
            self.assertEqual(p["sim_close_rad"], finger)
            self.assertEqual(
                [a for a, _ in p["steps"]],
                [
                    "open",
                    "descend",
                    "close",
                    "lift",
                    "transfer",
                    "lower",
                    "release",
                    "retreat",
                ],
            )
            self.assertEqual(p["steps"][4][1], [0, 0.065, 0])
        push = load("shared", "orange-bottle-push")["call"]()
        self.assertEqual(push["goal_delta_m"], [0, -0.08])
        self.assertEqual(push["tip_offset_m"], [0.022, 0.067, 0.033])

    def test_preview(self):
        self.assertEqual(
            self.real["call"](TASK, self.owner, self.planner, review=self.review)[
                "outcome"
            ],
            "preview",
        )
        self.owner.prepare.assert_not_called()
        self.owner.run.assert_not_called()

    def test_review_and_reconcile(self):
        self.assertEqual(self.run_stage()["outcome"], "pending")
        self.owner.prepare.assert_called_once_with(
            self.planner.next_stage.return_value[1],
            source_positions=list(range(17)),
            review=self.review,
        )
        self.owner.result.return_value = dict(outcome="verified")
        self.assertEqual(self.real["lookup"](self.owner, "one")["outcome"], "verified")
        self.owner.run.assert_called_once_with(self.owner.prepare.return_value)

    def test_lost_reply(self):
        self.owner.run.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            self.run_stage()
        self.planner.reserve.assert_called_once_with("approach", "one")
        self.owner.run.assert_called_once()

    def test_stop(self):
        self.owner.prepare.side_effect = RuntimeError("health veto")
        with self.assertRaises(RuntimeError):
            self.run_stage()
        self.owner.run.assert_not_called()
        self.owner.read.return_value["data"]["position"][0] = float("nan")
        with self.assertRaises(ValueError):
            self.run_stage()
        self.owner.run.assert_not_called()

    def test_bad_stage(self):
        for op in ["home", "sdk", "joint_mode", "grip"]:
            self.planner.next_stage.return_value = (
                "approach",
                dict(kind=op, side="right"),
            )
            with self.assertRaises(ValueError):
                self.run_stage()
        self.owner.prepare.assert_not_called()

    def test_observation_veto_and_units(self):
        self.planner.check_observation.return_value = False
        with self.assertRaisesRegex(RuntimeError, "observation"):
            self.run_stage()
        plan = self.planner.next_stage.call_args.args[0]
        self.assertNotIn("sim_close_rad", plan)
        self.assertNotIn("sim_open_rad", plan)
        self.owner.prepare.assert_not_called()
        self.owner.run.assert_not_called()

    def test_invalid_geometry(self):
        for point in [(1, 2), (0, 0, float("nan"))]:
            with self.assertRaises(ValueError):
                load("shared", "transfer")["call"]("cup", point, 0.03)

    def test_sim_stop(self):
        ctx = Mock()
        ctx.prepare.return_value = True
        ctx.confirm.return_value = False
        call = load("sim", "tabletop")["call"]
        primitive = Mock()
        call.__globals__["_skill"] = lambda env, name: (
            load("shared", TASK)["call"] if env == "shared" else primitive
        )
        with self.assertRaises(RuntimeError):
            call(TASK, ctx)
        primitive.assert_called_once_with(ctx, "right")
        ctx.verify.assert_not_called()

    def test_reservation_refused(self):
        self.planner.reserve.return_value = False
        with self.assertRaises(RuntimeError):
            self.run_stage()
        self.owner.run.assert_not_called()
