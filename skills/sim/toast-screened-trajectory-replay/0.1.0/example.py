"""Replay a synthetic screened command and check convergence/refusal."""
import json
from types import SimpleNamespace
import numpy as np
from skill import call

class Expert:
    def __init__(self,stuck=False):
        self.stuck=stuck
        self.rm=SimpleNamespace(get_joint=lambda robot:[[0.]*6],plan_ee=self.plan)
        self.calls=[];self.records=[]
        self.pose=np.eye(4)
    def plan(self,index,arm_name,result):
        if index!=0 or arm_name!="right_arm":raise ValueError("Wrong arm")
        return [{"trajectory":result["position"]}]
    def record(self,name,**data):
        self.records.append((name,data))
    def execute(self,rows):
        self.calls.append(len(rows))
        if len(self.calls)>1 and not self.stuck:self.pose[0,3]=.05
    def tool_pose(self,robot):return self.pose.copy()

def main():
    robot=SimpleNamespace(arm_name="right_arm")
    result=dict(status="Success",position=[[0.]*6,[.01]*6])
    target=np.eye(4);target[0,3]=.05
    exp=Expert()
    if call(exp,robot,target,result,[0.]*6,"synthetic") is not None or exp.calls!=[1,10]:
        raise ValueError("Replay or wait mismatch")
    bad=Expert(True)
    try:call(bad,robot,target,result,[0.]*6,"synthetic")
    except RuntimeError as exc:
        if str(exc)!="live_screen_tracking_failed" or bad.calls!=[1]+[10]*40:raise
        rejected=str(exc)
    else:raise ValueError("Failed tracking accepted")
    print(json.dumps(dict(passed=True,execute_sizes=exp.calls,wait_records=len(exp.records)-1,
                          rejected=rejected,failed_wait_batches=len(bad.calls)-1)))

if __name__=="__main__":main()
