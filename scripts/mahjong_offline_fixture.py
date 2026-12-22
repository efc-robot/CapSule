"""Deterministic host substitute for archived Mahjong contracts.

Actual bundled trajectory files are read by their archived names. Collision
bounds, robot state, IK, emission and carried-object updates are synthetic.
No native simulator is installed or started by this fixture.
"""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy.spatial.transform import Rotation

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "archive/source/table1000-sim/integrations/robodojo/mahjong_cap"
ASSETS = ROOT / "skills/sim/robodojo-mahjong/0.1.0"
LABELS = [f"mahjong{g}_{i}" for g in range(4) for i in range(3)] + ["mahjong4_0", "mahjong4_1"]
BONUS = "mahjong9_0"
UPRIGHT = [2**-.5, 2**-.5, 0., 0.]
BOUNDS = {"min": [-.01]*3, "max": [.01]*3, "sha256": hashlib.sha256(b"synthetic bounds").hexdigest()}
PRIORS = {
    "grasp_prior_380_415.npz": "3025c50b31c0b5e92612d5abd1eabccbf9ae53fc0b5507dbc3f614a19d2fbc60",
    "handover_prior_415_490.npz": "e4d162867d650d8a73a331b08ed89beb8405dc75444ef07ef38d1d7a632dc4ae",
    "validated_push_style.npz": "42a74e91c3467a5c3f11311204b52ebd6ce5509756ffffdafa862b3217235b26",
}


def matrix(pose):
    p = np.asarray(pose)
    result = np.eye(4)
    result[:3,:3] = Rotation.from_quat(p[[4,5,6,3]]).as_matrix()
    result[:3,3] = p[:3]
    return result


def pose(matrix):
    x,y,z,w = Rotation.from_matrix(matrix[:3,:3]).as_quat()
    return np.r_[matrix[:3,3],w,x,y,z]


@contextmanager
def archived_assets():
    """Resolve actual published priors, supply clearly synthetic bounds."""
    read_bytes, read_text, load = Path.read_bytes, Path.read_text, np.load
    for name, digest in PRIORS.items():
        if hashlib.sha256(read_bytes(ASSETS/name)).hexdigest() != digest:
            raise ValueError("Bundled prior digest mismatch: " + name)

    def resolve(path):
        p = Path(path)
        return ASSETS/p.name if p.parent == ARCHIVE and p.name in PRIORS else p

    def bytes_(path):
        return read_bytes(resolve(path))

    def text_(path, *args, **kwargs):
        if path == ARCHIVE/"enabled_collision_bounds.json":
            return json.dumps({"1": BOUNDS})
        return read_text(path,*args,**kwargs)

    def load_(file, *args, **kwargs):
        return load(resolve(file) if isinstance(file,(str,Path)) else file,*args,**kwargs)

    with patch.object(Path,"read_bytes",bytes_), patch.object(Path,"read_text",text_), patch.object(np,"load",load_):
        yield


@contextmanager
def job_folder():
    with TemporaryDirectory(dir=os.environ.get("CAPSULE_TEST_DIR")) as folder:
        yield Path(folder)


class Tile:
    def __init__(self, value):
        self.value = np.asarray(value,dtype=float)

    def get_current_dynamic_state(self):
        return SimpleNamespace(position=self.value[:3].copy(), orientation=self.value[3:].copy(),
                               linear_velocity=np.zeros(3), angular_velocity=np.zeros(3))


class Host:
    def __init__(self, folder, targets=None):
        self.num_envs = 1
        self.step_lim = 600
        self.take_action_cnt = [100]
        self.end_flag, self.success = [False], [False]
        self.targets = list(targets or LABELS[:3])
        self.kong = [[label] for label in self.targets]
        self.tiles = {name: Tile([-.3+i*.045,-.15,.8,*( [1,0,0,0] if name in self.targets else UPRIGHT)])
                      for i,name in enumerate(LABELS)}
        self.tiles[BONUS] = Tile([.313,-.15,.9,*UPRIGHT])
        self.instances = {name:f"mahjong_1_{i}" for i,name in enumerate([*LABELS,BONUS])}
        self.objects = {self.instances[name]: tile for name,tile in self.tiles.items()}
        self.scene_manager = SimpleNamespace(layout_manager=self, _rigid_and_dynamic_objects=[self.objects])
        self.reward_manager = SimpleNamespace(check_list=[["is_A_xy_distance_close_to_pos is_all_gripper_open"]],
                                              final_check_list=[[]], query_list=[[]])
        self.robot_manager = self
        names = [f"joint{i}" for i in range(6)]
        urdf = folder/"synthetic.urdf"
        urdf.write_text("<robot name='mock'>"+"".join(
            f"<joint name='{key}' type='revolute'><limit lower='-2' upper='2'/></joint>" for key in names)+"</robot>")
        self.robot_list = [SimpleNamespace(type="target", arm_name=side+"_arm", gripper_name=side+"_ee",
                           gripper_scale=[0,1], gripper_move={"sign":1},arm_joint_indices=list(range(6)),urdf_path=urdf)
                           for side in ("left","right")]
        lim = np.tile([-2.,2.],(1,6,1))
        self.robot_key = [SimpleNamespace(joint_names=names,data=SimpleNamespace(joint_pos_limits=lim,soft_joint_pos_limits=lim))
                          for _ in self.robot_list]
        self.tools = {"left_arm":np.array([-.4,-.2,1.,1.,0.,0.,0.]),
                      "right_arm":np.array([.3,-.3,1.,1.,0.,0.,0.])}
        self.grips = {"left_arm":.5,"right_arm":.5}
        self.pending = {}
        self.actions = []
        self.on_action = lambda stage: None

    def get_instance_name(self, *, env_idx, label):
        return self.instances[label]

    def get_scene_object(self, *, env_idx, inst_name):
        return self.objects[inst_name]

    def get_robot_by_arm_name(self, name):
        return next(r for r in self.robot_list if r.arm_name==name)

    def process_name(self, name):
        return name+"_joint_state"

    def get_real_endpose(self, robot, indices, is_relative=False):
        return [self.tools[robot.arm_name].copy()]

    def get_joint(self, robot, indices):
        return [np.zeros(6)]

    def get_end_effector_real_val(self, robot, indices):
        return [[self.grips[robot.arm_name]]]

    def solve_ik(self, *, target_pose, env_idx, robot, trans):
        if trans != "world":
            raise ValueError("Expected world IK input")
        self.pending[robot.arm_name] = np.asarray(target_pose)
        return {"status":"Success","joint_value":np.zeros(6)}

    def emit(self, action, metadata):
        for arm, value in self.pending.items():
            self.tools[arm] = value.copy()
        self.pending.clear()
        for robot in self.robot_list:
            key=self.process_name(robot.gripper_name)
            if key in action:
                self.grips[robot.arm_name]=float(action[key][0])
        stage=metadata["stage"]
        self.actions.append(stage)
        self.take_action_cnt[0]+=1
        self.on_action(stage)
        return True

    def initial_command(self):
        return {self.process_name(name):value for robot in self.robot_list
                for name,value in [(robot.arm_name,[0.]*6),(robot.gripper_name,[self.grips[robot.arm_name]])]}

    def identity(self, folder, case="make_kong__synthetic"):
        (folder/"identity.json").write_text(json.dumps(dict(case=case,job="synthetic-job",argv=["--out",str(folder)])))
        step=self.take_action_cnt[0]
        rows=[dict(event="submitted",original_action_index=step-1,metadata={},action=self.initial_command()),
              dict(event="completed",native_steps=step,metadata={})]
        (folder/"suffix_actions.jsonl").write_text("\n".join(map(json.dumps,rows))+"\n")
