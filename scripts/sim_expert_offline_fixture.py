"""Offline host substitutes for Table-1000 public expert functions."""
import ast
import builtins
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scripts import capsule_loader

ROOT = Path(__file__).resolve().parents[1] / "archive/source/table1000-sim/experts"


class PlanningFailed(RuntimeError):
    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


def methods(file, digest, owner, names, namespace):
    """Select exact host methods without importing the native planner."""
    tree=ast.parse(capsule_loader.verified_source(ROOT/file,digest))
    cls=next(node for node in tree.body if isinstance(node,ast.ClassDef) and node.name==owner)
    selected=[node for node in cls.body if isinstance(node,ast.FunctionDef) and node.name in names]
    if {node.name for node in selected}!=set(names):
        raise ValueError("Missing fixture method")
    scope=dict(namespace)
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(ROOT/file),"exec",optimize=0),scope)
    return [scope[name] for name in names]


class Solver:
    def __init__(self, ctx, arm):
        self.ctx=ctx
        self.arm=SimpleNamespace(name=arm,max_gap=.06)
        self.fail=False
        self.gap=.02
        self.constraint_arrival="saved"

    def finger_gap(self):
        return self.gap

    def move_to_pose_with_RRTConnect(self,target,*,goals):
        if self.fail:
            raise PlanningFailed("synthetic planning refusal")
        self.ctx.plans.append(goals[0].tolist())
        self.ctx.model.q[:]=goals[0]

    gripper,open_gripper,close_gripper=methods(
        "solver.py","fc043ddc748ecc78214c5686585bcdd3f59ecb44eaf39bf90ffc94d3dd2d4db9",
        "MotionSolver",["gripper","open_gripper","close_gripper"],
        dict(np=np,GRIPPER_TIME=.6,OPEN_GAP=.08,GRIPPER_THERE=.002,
             steps=lambda seconds:max(1,round(seconds/.04))))  # 25 Hz archived control tick.


class Host:
    def __init__(self):
        self.trace=None
        self.arms=["left","right"]
        self.model=SimpleNamespace(q=np.array([.2,.3]),arm_indices=lambda arm:[self.arms.index(arm)])
        self.home=np.zeros(2)
        self.held={}
        self.solvers={arm:Solver(self,arm) for arm in self.arms}
        self.ctx=self
        self.commands=[]
        self.plans=[]
        self.notes=[]
        self.straight_calls=[]
        self.refuse_straight=False

    def solver(self,arm):return self.solvers[arm]
    def skills(self):return self
    def step(self,action):self.commands.append(action)
    def note(self,name,**data):self.notes.append(dict(name=name,**data))

    def straight(self,arm,displacement,least):
        self.straight_calls.append(dict(arm=arm,displacement=displacement.tolist(),least=least))
        if self.refuse_straight:
            raise PlanningFailed("synthetic straight planning refusal")
        return .75

    ready,=methods("skills/base.py","7e270066923c42d27e6bd3287a382452692b72db09cedd3c3505cb46ec4276c8",
                   "Base",["ready"],dict(np=np,READY_TOLERANCE=.05,PlanningFailed=PlanningFailed))
    move_by_displacement,=methods("skills/push/motion.py","3c7d0f57d852b840916b7fc472bcf4d2da40ca30ca8054b3af48b085f39041d5",
                                  "Motion",["move_by_displacement"],dict(np=np))


@contextmanager
def expert_imports():
    """Stub unrelated native classes; the selected public functions and tracing are real."""
    names={
        "context":dict(ExpertFailed=RuntimeError,Unreachable=PlanningFailed),
        "skills.hold.frames":dict(Hand=object),
        "skills.base":dict(Base=type("Base",(),{})),
        "skills.chain":dict(InHand=object,Pick=object,Place=object,chain=lambda ctx, actions:None),
        "skills.common":dict(Unmet=RuntimeError,upright_need=None),
        "skills.hold.pick":dict(LIFT=.10,Grasping=type("Grasping",(),{})),
        "skills.hold.handover":dict(Handing=type("Handing",(),{})),
        "skills.push.motion":dict(Motion=type("Motion",(),{})),
        "skills.place.strict":dict(PLACE_ABOVE=.08,PLACE_CLEARANCE=.01,PLACE_MARGIN=.01,
                                  PLACE_STEP=.02,PLACE_TURNS=8,Placing=type("Placing",(),{})),
        "skills.hold.thin":dict(ThinPicking=type("ThinPicking",(),{})),
        "skills.hold.targets":dict(targets=None,target_groups=None,rim_sections=None),
    }
    original=builtins.__import__

    def imported(name,globals=None,locals=None,fromlist=(),level=0):
        prefix="table_1000.experts."
        if name.startswith(prefix) and name[len(prefix):] in names:
            return SimpleNamespace(**names[name[len(prefix):]])
        return original(name,globals,locals,fromlist,level)

    with patch.object(builtins,"__import__",imported):
        yield
