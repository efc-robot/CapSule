"""Run archived CPU contact callbacks with fake event subscriptions."""
import json
from types import ModuleType,SimpleNamespace
from unittest.mock import patch
from skill import call

def main():
    callbacks={}
    def subscribe(key):
        def register(fn):
            callbacks[key]=fn
            return object()
        return register
    carb=ModuleType("carb")
    carb.settings=SimpleNamespace(get_settings=lambda:SimpleNamespace(set_bool=lambda *args:None))
    omni=ModuleType("omni");physx=ModuleType("omni.physx")
    physx.get_physx_interface=lambda:SimpleNamespace(subscribe_physics_step_events=subscribe("step"))
    physx.get_physx_simulation_interface=lambda:SimpleNamespace(subscribe_contact_report_events=subscribe("report"))
    pxr=ModuleType("pxr");pxr.PhysicsSchemaTools=SimpleNamespace(intToSdfPath=lambda x:x)
    modules={"carb":carb,"omni":omni,"omni.physx":physx,"pxr":pxr}
    def header(a,b,kind):
        return SimpleNamespace(collider0=a,collider1=b,type=kind,contact_data_offset=0,num_contact_data=1)
    def point(sep):
        return SimpleNamespace(separation=sep,impulse=[0,0,2.],normal=[0,0,1.],position=[0,0,0])
    with patch.dict("sys.modules",modules):
        observer=call({"/robot":"robot","/table":"table","/other":"other"},["robot"],.01)
        callbacks["step"](.01)
        with observer.observe_impulses(lambda *args:None):
            callbacks["report"]([header("/robot/finger","/table","FOUND")],[point(-.002)])
        callbacks["step"](.01)
        callbacks["report"]([header("/robot/finger","/table","PERSIST")],[point(.001)])
        callbacks["report"]([header("/other","/table","FOUND")],[point(-.003)])
        if observer.open or len(observer.events)!=1 or observer.surface_contacts:
            raise ValueError("Touch filtering differs")
        event=observer.events[0]
        if event["start"]!=.01 or event["end"]!=.02 or event["max_penetration_m"]!=.002:
            raise ValueError("Interval differs")
        total=observer.take_impulses()
        if total!={("robot.finger","table"):4.} or observer.take_impulses():
            raise ValueError("Impulse accumulation differs")
        observer.close()
        observer.clear()
        if observer.intervals() or observer.time!=0 or observer.subscription is not None:
            raise ValueError("Reset differs")
    print(json.dumps(dict(passed=True,interval=event,normal_impulse_ns=4.,unwatched_ignored=True,separated_closed=True)))

if __name__=="__main__":main()
