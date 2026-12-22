"""Additional offline expert-host fixtures for the public skill wrappers."""
import builtins
from contextlib import contextmanager, nullcontext
from dataclasses import replace
from types import SimpleNamespace
from unittest.mock import patch
import math

import numpy as np

from scripts import capsule_loader
from scripts.sim_expert_offline_fixture import Host as PreviousHost, PlanningFailed, expert_imports, methods, ROOT


class Unmet(PlanningFailed):
    pass


def definitions(file,digest,names,namespace):
    return capsule_loader.pinned_definitions(ROOT/file,digest,names,namespace)


base_math=definitions("skills/base.py","7e270066923c42d27e6bd3287a382452692b72db09cedd3c3505cb46ec4276c8",
                      {"drive","wrapped"},dict(np=np,BASE_TOLERANCE=(.005,np.radians(1.))))
frames_digest="a0633367cf757b95f091531e640aee0fea4500ddf02befb8da519d6c4a185cd9"
frame_math=definitions("skills/hold/frames.py",frames_digest,{"standoff","translated"},dict(np=np))


class Host(PreviousHost):
    def __init__(self):
        super().__init__()
        self.geometry={}
        self.spec=SimpleNamespace(base=True,arms={a:SimpleNamespace(finger_links=[a+"_finger"]) for a in self.arms})
        self.events=[]
        self.position=np.zeros(3)
        self.braced=False
        self.opening=0.
        self.thin=False
        self.fail_grasp=False
        self.fail_push=False
        self.fail_route=False
        self.fail_withdraw=False
        self.object_pose=np.eye(4)
        self.scene=SimpleNamespace(TABLE={})
        self.segments=0
        self.fail_slide=False
        for arm,solver in self.solvers.items():
            solver.world=SimpleNamespace(allow=lambda names,others,value=True,a=arm:self.events.append(
                ["allow",a,list(names),list(others),value]),objects={})
            solver.detach=lambda name,a=arm:self.events.append(["detach",a,name])
            solver.sync=lambda a=arm:self.events.append(["sync",a])
            solver.tcp=lambda:np.eye(4)
            solver.allow=lambda names,value=True,a=arm:self.events.append(["finger_allow",a,list(names),value])
            solver.first_reachable=self.first_reachable
            solver.move_to_pose_with_screw=lambda target,**kw:self.events.append(["screw",target[:3,3].tolist(),kw])

    def target(self,obj,part=None,shape=None,offset=None,body=None):
        return SimpleNamespace(obj=obj,body=body or obj+":body",names=[obj+":body"],rim=False,container=False)

    def holding(self,obj):
        return next((a for a,v in self.held.items() if v["target"].obj==obj),None)

    def fail(self,reason,*args,**kwargs):
        raise PlanningFailed(reason)

    def hold(self,seconds):self.events.append(["hold",seconds])
    def poses(self):return {"box:body":self.object_pose.copy(),"drawer:body":self.object_pose.copy()}
    def pose(self,obj,body):return self.object_pose.copy()
    def shoulder(self,arm):return np.zeros(3)
    def base_transform(self):return np.eye(4)
    def base_pose(self):return self.position.copy()
    def base_for(self,poses,arms,need,path,touch,relocate=False,**kwargs):
        self.events.append(["base_for",arms,path])
        return np.array([.1,0.,0.])
    def base_route(self,before,chosen):
        return None if self.fail_route else [chosen]
    def move_base(self,distance,turn,settle=.5):
        self.events.append(["base_move",distance,turn])
        self.position[0]+=distance
    def note_relocated(self,before):self.events.append(["relocated",self.position.tolist()])

    make_room,=methods("skills/base.py","7e270066923c42d27e6bd3287a382452692b72db09cedd3c3505cb46ec4276c8",
                       "Base",["make_room"],dict(np=np,drive=base_math["drive"],BASE_TOLERANCE=(.005,np.radians(1.)),BASE_SETTLE=.5))

    def held_record(self,target,riders=()):
        return dict(target=target,grasp=dict(open_gap=.04),supports=["support"],
                    carried=[],riders=list(riders),carry_permissions=[["box:body","support"]])

    def grasp(self,group,arm=None,point=None,approach=None,then=None,max_angle=None,**kwargs):
        target=group[0] if isinstance(group,list) else group
        angle=None if max_angle is None else float(max_angle)
        self.events.append(["grasp",target.obj,arm,angle])
        if self.fail_grasp or (angle is not None and angle<.2):
            raise PlanningFailed("no reachable grasp")
        chosen=arm or "left"
        self.held[chosen]=self.held_record(target)
        return dict(arm=chosen,grasp=dict(open_gap=.04),supports=["support"],finger_gap=.02,
                    regrasps=0,choice_s=0.,tcp_object=np.eye(4).tolist(),closure_check={"held":True})

    def thin_geometry(self,target):
        return SimpleNamespace(kind="sheet") if self.thin else None
    def lift_grasp(self,target,result,height):
        self.events.append(["lift",height])
        if height<=0:raise ValueError("a grasp proof needs a positive lift")
        result.update(rise=height,lift_check={"held":True})

    pick,=methods("skills/hold/pick.py","531f67d7e0d4a6eefc8e92c1df2a2fc9ee25561acd7efa2585b654c842027aec",
                  "Grasping",["pick"],dict(Unreachable=PlanningFailed,Unmet=Unmet,LIFT=.10))

    def hand_over(self,target,giver,to,need):
        self.events.append(["hand_over",giver,to])
        self.held[to]=self.held.pop(giver)
        return dict(arm=to,giver=giver,grasp={"open_gap":.04},tcp_object=np.eye(4).tolist(),pose=np.eye(4).tolist())

    handover,=methods("skills/hold/handover.py","688f62ff526b7972fdb42d7bc7ebe842dc9063592ee4ec12edd28677d16bd35d",
                      "Handing",["handover"],dict(replace=replace))

    def place(self,obj,region,arm,near,keep_out,clearance,above,step,margin,orientation,turns):
        selected=arm or self.holding(obj)
        if selected is None or self.holding(obj)!=selected:raise ValueError(f"{obj!r} is not held")
        self.events.append(["place",obj,selected,clearance,above,orientation,turns])
        self.held.pop(selected)
        return dict(arm=selected,spot=[.05,.02,0.,1.],object=np.eye(4).tolist())

    def push(self,target,direction,distance,arm=None):
        self.events.append(["push",target.obj,list(direction),distance,arm])
        if self.fail_push:raise PlanningFailed("synthetic push refusal")
        if target.obj=="drawer":self.opening=0.
        return dict(arm=arm or "left",tilt=0.,moved=distance)

    def first_reachable(self,moves,execute=lambda move:move()):
        if self.fail_withdraw:raise PlanningFailed("synthetic retreat refusal")
        return execute(moves[0])

    release,=methods("skills/push/motion.py","3c7d0f57d852b840916b7fc472bcf4d2da40ca30ca8054b3af48b085f39041d5",
                      "Motion",["release"],dict(standoff=frame_math["standoff"],translated=frame_math["translated"],
                                               SHORT_RETREAT=.02,RETREATS=(.05,.03)))

    def _slide_segment(self,target,arm,height,prepared,search):
        self.segments+=1
        return dict(edge="synthetic-edge",remaining_command_m=.04,budget_span_m=.02,
                    overhang_m=0. if self.fail_slide else self.segments*.01,
                    required_overhang_m=.02,planned_overhang_m=.02,arm=arm or "left")
    def _edge_grasp_available(self,target,result,height):return not self.fail_slide

    slide_to_edge,=methods("skills/hold/thin.py","83a4907c195b55324035f98f2342137ba0542e6218d8d3d775fa24fa6e921a8e",
                           "ThinPicking",["slide_to_edge"],dict(math=math,MAX_REGRASPS=2,
                           table_edges=lambda *args:["synthetic-edge"],
                           PreparationSearch=lambda *args:SimpleNamespace(limit=12)))

    def move_by_displacement(self,arm,displacement,drag=None,least=1.):
        self.events.append(["drawer_move",arm,list(displacement),list(drag),least])
        self.opening+=float(displacement[0])
        return 1.


def semantic_fixture(host):
    """Use actual open/close implementations with a mock slider and support."""
    joint=SimpleNamespace(child="body",parent="housing",handle="handle",direction=lambda pose:np.array([1.,0.,0.]))
    joints=SimpleNamespace(slider=lambda *args:joint,opening=lambda *args:host.opening,
                           is_open=lambda ctx,obj,name,amount:abs(host.opening-amount)<1e-9,
                           is_closed=lambda *args:abs(host.opening)<1e-9)
    def require(ctx,ok,reason,**kwargs):
        if not ok:raise PlanningFailed(reason)
    return SimpleNamespace(**{k:v for k,v in definitions(
        "skills/semantic.py","721ce4e8ece4e3fff615aed8a4f3434ad25d0cdff2b50ed57a4b79c02d9e5222",
        {"_open","_close"},dict(np=np,drawer_joints=joints,skills=SimpleNamespace(retry=lambda ctx,checked:checked()),
                               nullcontext=nullcontext,ExpertFailed=PlanningFailed,require=require,
                               PULLS=3,PULL_LEAST=.25,PUSH_PAST=.003,OPEN_ANGLES=np.radians([10.,20.])))
                              .items() if k in ("_open","_close")})


@contextmanager
def imports(host):
    with expert_imports():
        original=builtins.__import__
        def imported(name,globals=None,locals=None,fromlist=(),level=0):
            if name=="table_1000.experts.skills.common":
                return SimpleNamespace(Unmet=Unmet,upright_need=lambda need:False)
            if name=="table_1000.experts.skills.hold.targets":
                return SimpleNamespace(targets=lambda skills,obj,part,shape,offset,body:[skills.target(obj,part,shape,offset,body)],
                                       target_groups=lambda rows:[rows],rim_sections=lambda *args:None)
            if name=="table_1000.experts.skills" and "semantic" in (fromlist or ()):
                return SimpleNamespace(semantic=semantic_fixture(host))
            if name=="table_1000.experts.skills.drawer.bracing":
                return SimpleNamespace(brace=lambda ctx,obj,j,active,*args:nullcontext(active),
                                       stability=lambda *args:nullcontext())
            return original(name,globals,locals,fromlist,level)
        with patch.object(builtins,"__import__",imported):
            yield
