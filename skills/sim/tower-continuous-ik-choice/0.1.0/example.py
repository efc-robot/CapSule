"""Rank actual source candidate output using a synthetic 32-seed IK solver."""
import json
import math
from pathlib import Path
import sys
from types import SimpleNamespace
import numpy as np
from skill import call
sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
try:
    from scripts.capsule_loader import pinned_definitions
finally:
    sys.path.pop(0)

class Tensor:
    def __init__(self,value):self.value=np.asarray(value)
    def detach(self):return self
    def cpu(self):return self
    def numpy(self):return self.value

def main():
    source=Path(__file__).resolve().parents[4]/"archive/source/table1000-sim/experts/robodojo_tower/tower_cap/legal_joint_representative.py"
    nearest=pinned_definitions(source,"8fd429c978ef8e6d8329fa6eba52fd734a3f6a0c116db3f639863c2ca7d49426",{"nearest_legal"},dict(np=np,math=math))["nearest_legal"]
    values=np.zeros((1,32,2));values[0,0]=[.1,2*math.pi+.08];values[0,1]=[.07,.05];values[0,2]=[.02,.02]
    success=np.zeros((1,32),bool);success[0,:3]=True
    feasible=success.copy();feasible[0,2]=False
    seen=[]
    def solve(**kw):
        if kw["return_seeds"]!=32:raise ValueError("Incorrect seed request")
        return SimpleNamespace(js_solution=SimpleNamespace(position=Tensor(values),joint_names=["b","a"]),
                               success=Tensor(success),feasible=Tensor(feasible))
    solver=SimpleNamespace(config=SimpleNamespace(num_seeds=32),solve_pose=solve)
    planner=SimpleNamespace(ik_solver=solver,active_joints_name=["a","b"])
    limits=np.array([[-1.,1.],[-1.,1.]])
    args=(planner,"synthetic-goal","synthetic-state",[0.,0.],nearest,(["revolute"]*2,limits,limits,limits))
    chosen=call(*args,diagnose=seen.append)
    if not np.allclose(chosen,[.05,.07]) or [r["candidate"] for r in seen]!=[0,1]:
        raise ValueError("Incorrect feasible candidate ranking")
    feasible[:]=False
    try:call(*args)
    except RuntimeError as exc:
        if "no successful legal continuous candidate" not in str(exc):raise
        rejected=str(exc)
    else:raise ValueError("Empty candidate set accepted")
    solver.config.num_seeds=16
    try:call(*args)
    except ValueError as exc:
        if "seed count" not in str(exc):raise
        seeds=str(exc)
    else:raise ValueError("Wrong seed count accepted")
    print(json.dumps(dict(passed=True,chosen_rad=chosen.tolist(),accepted_candidates=[r["candidate"] for r in seen],rejected=[rejected,seeds])))

if __name__=="__main__":main()
