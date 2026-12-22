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
    with archived_assets(),job_folder() as folder:
        host=Host(folder);host.identity(folder)
        host.tools["right_arm"]=host.tiles[BONUS].value.copy()
        def follow(stage):
            host.tiles[BONUS].value=host.tools["right_arm"].copy()
        host.on_action=follow
        certificate=dict(schema="immutable_receiver_reference_v1",arm_tag="right_arm",object_label=BONUS,
                         object_in_link6=np.eye(4).tolist(),evidence_id="synthetic-reference")
        result=call(host,host.emit,folder,certificate,"synthetic-job")
        if result["status"]!="supported_release_observed" or not result["released"] or result["native_terminal_success"]:
            raise ValueError("Synthetic placement differs: "+str(result["status"])+" "+str(result.get("extra")))
        success=dict(status=result["status"],actions=result["place_actions"],released=result["released"],
                     native_terminal_success=result["native_terminal_success"])
    with job_folder() as folder:
        host=Host(folder)
        rejected=call(host,host.emit,folder,{"schema":"wrong"},"synthetic-job")
        if rejected["status"]!="invalid_receiver_reference_identity" or host.actions:
            raise ValueError("Bad certificate was not refused")
    print(json.dumps(dict(passed=True,success=success,rejected=rejected["status"])))

if __name__=="__main__":main()
