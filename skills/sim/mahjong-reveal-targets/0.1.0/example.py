"""Offline synthetic host; archived prior bytes retain their actual digests."""
import json
from pathlib import Path
import sys
import numpy as np
from skill import call
sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
try:
    from scripts.mahjong_offline_fixture import Host, LABELS, BONUS, UPRIGHT, BOUNDS, ASSETS, archived_assets, job_folder, matrix, pose
finally:
    sys.path.pop(0)

def main():
    from unittest.mock import patch
    with archived_assets(),job_folder() as folder,patch.dict("os.environ",{"CAP_REVEAL_ARM_AUDIT":"","CAP_MOTION_AUDIT":""}):
        targets=LABELS[:2];host=Host(folder,targets=targets)
        host.tiles[targets[1]].value[3:]=UPRIGHT
        def follow(stage):
            for label in targets:
                if stage==label+"_contact":host.tiles[label].value[3:]=[1,0,0,0]
        host.on_action=follow
        result=call(host,host.emit,host.initial_command(),targets)
        if result["status"]!="revealed" or result["order"]!=targets or host.actions.count("close_at_clearance")!=8 or host.actions.count("entry_target_motion_resolution")!=2:
            raise ValueError("Reveal sequence differs: "+str(result))
        successes=dict(status=result["status"],order=result["order"],actions=len(host.actions),
                       close_actions=host.actions.count("close_at_clearance"),settle_actions=host.actions.count("entry_target_motion_resolution"))
    with job_folder() as folder:
        host=Host(folder,targets=targets);host.tiles[LABELS[2]].value[3:]=[1,0,0,0]
        try:call(host,host.emit,host.initial_command(),targets)
        except RuntimeError as exc:
            if str(exc)!="standing hand tile tilted: "+LABELS[2] or host.actions:raise
            rejected=str(exc)
        else:raise ValueError("Non-target tilt accepted")
    print(json.dumps(dict(passed=True,success=successes,rejected=rejected)))

if __name__=="__main__":main()
