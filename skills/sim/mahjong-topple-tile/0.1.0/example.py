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
    with archived_assets(),job_folder() as folder,patch.dict("os.environ",{"CAP_REVEAL_ARM_AUDIT":""}):
        host=Host(folder,targets=[LABELS[0],LABELS[1]])
        label=LABELS[2]
        class Motion:
            def __init__(self):self.env=host;self.pos=np.array([0,0,1,1,0,0,0.]);self.calls=[]
            def tool(self):return self.pos.copy()
            def move(self,goal,stage,*args):
                self.pos=np.asarray(goal);self.calls.append(stage)
                if stage.endswith("_contact"):host.tiles[label].value[3:]=[1,0,0,0]
        motion=Motion()
        if call(motion,label) is not None or len(motion.calls)!=30 or motion.calls[-1]!=label+"_retreat":
            raise ValueError("Topple template call sequence differs")
        try:call(motion,label)
        except ValueError as exc:
            if str(exc)!="expected upright tile: "+label or len(motion.calls)!=30:raise
            rejected=str(exc)
        else:raise ValueError("Nonupright tile accepted")
        print(json.dumps(dict(passed=True,moves=len(motion.calls),contact_waypoints=motion.calls.count(label+"_contact"),rejected=rejected)))

if __name__=="__main__":main()
