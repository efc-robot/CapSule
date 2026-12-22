"""Synthetic Table-1000 tower runtime for exercising S1/S2 orchestration.

The archive's actual contracts and geometry checks run, while preflight planning,
native execution and object feedback are explicit deterministic substitutes.
"""
import builtins
from contextlib import contextmanager
import itertools
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

ROOT=Path(__file__).resolve().parents[1]
TOWER="table_1000.experts.robodojo_tower.tower_cap"

def box(half=(.02,.02,.02)):
    return np.array(list(itertools.product(*[(-x,x) for x in half])),dtype=float)

@contextmanager
def folder():
    with TemporaryDirectory(dir=os.environ.get("CAPSULE_TEST_DIR")) as path:
        yield Path(path)


class Runtime:
    def __init__(self,output):
        self.out=output
        self.env=SimpleNamespace(take_action_cnt=[0],step_lim=100,end_flag=[False],success=[False])
        self.scene={"block":dict(vertices=box().tolist(),category="2"),
                    "left_support":dict(vertices=box().tolist(),category="2"),
                    "right_support":dict(vertices=box().tolist(),category="2")}
        self.objects={"block":np.array([0.,0.,.02,1.,0.,0.,0.]),
                      "left_support":np.array([-.025,0.,.02,1.,0.,0.,0.]),
                      "right_support":np.array([.025,0.,.02,1.,0.,0.,0.])}
        self.table=0.
        self.home={"left_arm":[0,0,.3,1,0,0,0],"right_arm":[0,0,.3,1,0,0,0]}
        self.calibration={}
        self.context=None
        self.template=np.eye(4)
        self.sha="synthetic-planner"
        self.held=None
        self.references={}
        self.active_arms=[]
        self.events=[]
        self.lift=.02
        self.motion=SimpleNamespace(arms={a:SimpleNamespace(grip_key=a+"_grip") for a in self.home},
                                    cmd={a+"_grip":[.4] for a in self.home},send=self.send,guard=self.guard)
        self.reset_snapshot=self.snapshot()
        self.disturb=False
        self.fail_child=False

    def snapshot(self):
        return dict(objects={k:dict(pose=p.tolist()) for k,p in self.objects.items()})

    def read_object(self,key):return self.objects[key].copy()
    def record(self,**data):self.events.append(("record",data.get("stage")))
    def guard(self):self.events.append(("guard",self.held))

    def capture(self,object_id,arms):
        if self.held is not None:raise RuntimeError("Cannot recapture fixture hold")
        self.held=object_id
        self.active_arms=list(arms)
        self.references={a:np.eye(4) for a in arms}
        self.events.append(("capture",object_id))

    def send(self,stage):
        self.env.take_action_cnt[0]+=1
        self.events.append(("send",stage))

    def execute(self,cert,call):
        # A fixture certificate is a scripted action/feedback record, not a
        # claimed native planner output. These operations are the host boundary.
        for row in cert["path"]:
            self.events.append(("execute",row["stage"]))
            call.row["stage"]=row["stage"]
            self.env.take_action_cnt[0]+=1
            if row["stage"]=="physical_hold_lift":
                self.objects[self.held][2]+=self.lift
            elif row["stage"]=="fixture_transport":
                self.objects[self.held]=np.array(row["goal"],float)
            elif row["stage"]=="fixture_clear" and self.disturb:
                self.objects["left_support"][0]+=.003

    def call(self,name,params,operation):
        # Use the actual archived call-record wrapper with an explicitly
        # offline mode; timestamps and IDs stay in the scratch logs.
        from table_1000.experts.robodojo_tower.tower_cap.skill_contract import SkillCall
        call=SkillCall(self.out,name,params,self.env,mode="offline-mock-contract")
        call.observe=self.snapshot
        return call.invoke(lambda:operation(call))


@contextmanager
def planner_fixture(rt):
    original=builtins.__import__
    def plan_carry(state,calibration,scene,table,request,sha):
        return {"path":[dict(stage="physical_hold_lift"),dict(stage="fixture_transport",goal=request["goal"])]}
    def symmetric(state,calibration,scene,table,request,sha,include_lift):
        return dict(path=[dict(stage="fixture_transport",goal=request["goal"])], selected_goal=request["goal"])
    def acquire(*args):
        return dict(path=[dict(stage="fixture_acquire")])
    def clear(state,calibration,scene,table,request,sha):
        return dict(path=[dict(stage="fixture_clear")])
    def observed_plan(state,calibration,scene,table,request,sha,refs,*args):
        return dict(certificate=plan_carry(state,calibration,scene,table,request,sha))
    def observed_execute(runtime,request,call):
        runtime.execute(dict(path=[dict(stage="fixture_transport",goal=request["goal"])]),call)
        return dict(selected_goal=request["goal"],mode="synthetic-feedback")

    def imported(name,globals=None,locals=None,fromlist=(),level=0):
        if level==1 and name=="planner":
            module=original(name,globals,locals,fromlist,level)
            module.plan_carry=plan_carry
            module.plan_symmetric_transport=symmetric
            module.plan_acquire=acquire
            module.plan_clear=clear
            return module
        if level==1 and name=="feedback_transport":
            return SimpleNamespace(plan_observed_transport=observed_plan,execute_observed_transport=observed_execute)
        return original(name,globals,locals,fromlist,level)
    with patch.object(builtins,"__import__",imported):
        yield


def status(row):
    return {k:row.get(k) for k in ("status","stage","reason","actions_used")}


@contextmanager
def strategy_fixture(rt,plan,fail_index=None):
    """Use actual S2 dispatch/termination with supplied role-plan and S1 stub results."""
    calls=[]
    original=builtins.__import__
    def build(env,emit,last,out):return rt,{"mode":"empty"}
    def structure(runtime,entry):return plan
    def single(runtime,object_id,arm,goal,supports,**opts):
        calls.append(dict(kind="single",object=object_id,arm=arm,supports=supports,
                          yaw=opts["goal_yaw_symmetries"],allow_table=opts["allow_table"],return_home=opts["return_home"]))
        return result(object_id)
    def paired(runtime,object_id,arms,goal,supports,**opts):
        calls.append(dict(kind="paired",object=object_id,arms=arms,supports=supports,return_home=opts["return_home"]))
        return result(object_id)
    def result(object_id):
        if fail_index is not None and len(calls)==fail_index:
            return dict(status="inapplicable",reason="synthetic child refusal",stage="applicability")
        return dict(status="completed",stage="postconditions")
    def imported(name,globals=None,locals=None,fromlist=(),level=0):
        if level==1 and name=="scene_adapter":
            return SimpleNamespace(build_runtime=build,structure_plan=structure)
        if level==1 and name=="skills":
            return SimpleNamespace(pick_place_block=single,place_board_bimanual=paired)
        return original(name,globals,locals,fromlist,level)
    with patch.object(builtins,"__import__",imported):
        yield calls
