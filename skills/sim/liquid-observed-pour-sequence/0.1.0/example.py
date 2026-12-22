"""Exercise the archived sequence with a synthetic Motion/scene, no simulator."""
import builtins
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy.spatial.transform import Rotation
from skill import call


def quaternion(degrees):
    x, y, z, w = Rotation.from_euler("y", degrees, degrees=True).as_quat()
    return [w, x, y, z]


class Scene:
    def __init__(self, drift=False):
        self.take_action_cnt = [1]
        self.step_lim = 400
        self.end_flag = [False]
        self.success = [False]
        self.position = np.zeros(6)
        self.bottle = np.array([0., 0., .05, *quaternion(80)])
        self.cup = np.array([0., 0., 0., 1., 0., 0., 0.])
        self.scene_manager = SimpleNamespace(layout_manager=self)
        self.reward_manager = SimpleNamespace(func_parser=self)
        self.stages = []
        self.drift = drift

    def get_instance_name(self, *, env_idx, label):
        return label

    def get_instance_pose(self, *, inst_name, env_idx):
        pose = getattr(self, inst_name)
        return pose[:3].copy(), pose[3:].copy()

    def get_instance_bbox_vertices(self, *, inst_name, env_idx):
        return [[-.01, -.01, -.02], [.01, .01, 0.]]

    def is_A_fluid_in_B(self, arguments):
        if arguments["percentage_threshold"] != .97 or arguments["label_A"] != "wine":
            raise ValueError("Unexpected native predicate arguments")
        return float(self.stages.count("S1_pretilted_aligned_dwell") >= 4)


class Motion:
    """Ideal host substitute; it emits no actual actions."""
    def __init__(self, env, emit, last, arm):
        self.env, self.emit, self.arm = env, emit, arm
        self.arm_key, self.grip_key = "arm", "grip"
        self.cmd = dict(last)
        limit = np.tile([-2., 2.], (6, 1))
        self.limits = (["revolute"] * 6, limit, limit.copy(), limit.copy())
        self.rm = self
        self.guard = lambda: None

    def get_joint(self, arm, indices):
        return [self.env.position.copy()]

    def tool(self):
        # The synthetic tool is rigidly attached to the bottle.
        return self.env.bottle.copy()

    def send(self, stage):
        if self.env.take_action_cnt[0] >= self.env.step_lim:
            raise RuntimeError("Synthetic budget exhausted")
        self.env.stages.append(stage)
        self.env.position[:] = self.cmd["arm"]
        angles = dict(S1_angled_side_approach=100., S1_controlled_pour_tilt=145.,
                      S1_return_upright=0.)
        if stage in angles:
            self.env.bottle[3:] = quaternion(angles[stage])
        if self.env.drift and stage == "S1_angled_side_approach":
            self.env.cup[0] += .02
        self.env.take_action_cnt[0] += 1
        self.emit(self.cmd, {"stage": stage})
        self.guard()


def main():
    original_import = builtins.__import__

    def imported(name, globals=None, locals=None, fromlist=(), level=0):
        if name == "tower_cap.motion" and "Motion" in fromlist:
            return SimpleNamespace(Motion=Motion)
        return original_import(name, globals, locals, fromlist, level)

    def scenario(drift):
        scene = Scene(drift)
        plan = dict(
            case="synthetic", arm="left", source_joints_rad=[0.]*6, T=1, E=26,
            native_total_limit=400, modeled_geometry_actions=3,
            source_tip_pose={
                "bottle": dict(position=scene.bottle[:3].tolist(), quaternion=scene.bottle[3:].tolist()),
                "cup": dict(position=scene.cup[:3].tolist(), quaternion=scene.cup[3:].tolist()),
            },
            stages=[
                dict(stage="continue_angled_side_approach",joint_commands_rad=[[.05]*6]),
                dict(stage="continue_controlled_pour",joint_commands_rad=[[.10]*6]),
                dict(stage="coupled_side_retreat",joint_commands_rad=[[.0]*6]),
            ],
        )
        last = dict(arm=[0.]*6, grip=[.7])
        emitted = []
        def emit(command, metadata):
            emitted.append(metadata["stage"])
            return True
        with TemporaryDirectory(dir=os.environ.get("CAPSULE_TEST_DIR")) as folder:
            with patch.object(builtins, "__import__", imported):
                try:
                    result = call(scene, emit, last, folder, plan)
                except RuntimeError as exc:
                    if not drift or str(exc) != "Cup moved outside the screened pretilted path":
                        raise
                    if len(emitted) != 1:
                        raise ValueError("Excess commands after synthetic cup drift")
                    return dict(error=str(exc), emitted=emitted)
            records = [json.loads(line) for line in
                       (Path(folder)/"liquid_s1_calls.jsonl").read_text().splitlines()]
        stop = next(row for row in records if row["stage"]=="S1_stop_pouring")
        if (drift or result != dict(case="synthetic",native_fluid_ready_before_return=True,
                                     task_terminal=False,native_success=False)
                or stop["dwell_actions"] != 4 or stop["reserved_withdrawal_actions"] != 6
                or len(emitted) != 12 or scene.take_action_cnt[0] != 13
                or emitted[-5:] != ["S1_upright_native_completion"]*5):
            raise ValueError("Synthetic pour sequence output differs")
        return dict(result=result, actions=len(emitted), dwell=stop["dwell_actions"],
                    reserve=stop["reserved_withdrawal_actions"], stages=emitted)

    print(json.dumps(dict(passed=True, success=scenario(False), rejected=scenario(True))))


if __name__ == "__main__":
    main()
