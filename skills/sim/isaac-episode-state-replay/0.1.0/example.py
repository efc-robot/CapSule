"""Restore a nested synthetic state through a fake scene and PhysX interface."""
import json
from types import ModuleType,SimpleNamespace
from unittest.mock import patch
from skill import call

class Tensor:
    def __init__(self,value,fail=False):self.value=value;self.fail=fail
    def to(self,device):
        if self.fail:raise ValueError("synthetic tensor transfer refused")
        return (self.value,device)

def main():
    calls=[]
    omni=ModuleType("omni");physx=ModuleType("omni.physx")
    physx.get_physx_interface=lambda:SimpleNamespace(update_transformations=lambda *flags:calls.append(["update",*flags]))
    modules={"omni":omni,"omni.physx":physx,"torch":ModuleType("torch"),"h5py":ModuleType("h5py")}
    env=SimpleNamespace(device="cpu",env=SimpleNamespace(
        scene=SimpleNamespace(reset_to=lambda state,is_relative:calls.append(["reset",state,is_relative])),
        sim=SimpleNamespace(forward=lambda:calls.append(["forward"]))),
        place_kinematic=lambda state:calls.append(["place",state]))
    with patch.dict("sys.modules",modules):
        if call(env,{"rigid":{"pose":Tensor([1,2,3])}}) is not None:raise ValueError("Unexpected return")
        expected={"rigid":{"pose":([1,2,3],"cpu")}}
        if calls!=[["reset",expected,True],["place",expected],["forward"],["update",False,True]]:
            raise ValueError("Restore order differs")
        try:call(env,{"rigid":{"pose":Tensor([],True)}})
        except ValueError as exc:
            if str(exc)!="synthetic tensor transfer refused" or len(calls)!=4:raise
            rejected=str(exc)
        else:raise ValueError("Bad tree accepted")
    print(json.dumps(dict(passed=True,operations=[row[0] for row in calls],relative=True,rejected=rejected)))

if __name__=="__main__":main()
