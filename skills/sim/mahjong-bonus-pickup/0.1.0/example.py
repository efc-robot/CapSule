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
    with archived_assets(), job_folder() as folder:
        host=Host(folder);host.identity(folder)
        host.tiles[BONUS].value=np.array([-.39969244599342346,-.050051696598529816,.8145018815994263,
            -5.77009768676362e-6,.7078030705451965,.7064098119735718,2.9887480195611715e-5])
        with np.load(ASSETS/"grasp_prior_380_415.npz") as prior:
            host.tools["left_arm"]=prior["entry_left_link6"].copy()
        with np.load(ASSETS/"handover_prior_415_490.npz") as prior:
            host.tools["right_arm"]=prior["entry_right"].copy()
        (folder/"bonus_collision_equivalence.json").write_text(json.dumps(dict(equivalent=True,
            actual_instance=host.instances[BONUS],actual_category="1",assets=[dict(asset_sha256=BOUNDS["sha256"])])))
        held=[None]
        def follow(stage):
            if stage=="bonus_original_pose_row_397":
                held[0]=np.linalg.solve(matrix(host.tools["left_arm"]),matrix(host.tiles[BONUS].value))
            elif held[0] is not None:
                host.tiles[BONUS].value=pose(matrix(host.tools["left_arm"])@held[0])
        host.on_action=follow
        result=call(host,host.emit,folder)
        if result["status"]!="bonus_pickup_lift_observed" or not result["pickup_reference_certified_by_lift"] or result["counts_as_success"]:
            raise ValueError("Synthetic pickup contract differs: "+str(result["status"])+" "+str(result.get("extra")))
        if result["native_end"]-result["native_begin"]!=len(host.actions):
            raise ValueError("Action count differs")
        reference=json.loads((folder/"mahjong_bonus_pickup/first_grasp_reference.json").read_text())
        if reference["original_row"]!=397 or reference["reset_allowed"] is not False:
            raise ValueError("Reference provenance differs")
        success=dict(status=result["status"],actions=result["bonus_actions"],
                     native_end=result["native_end"],reference_row=397,counts_as_success=result["counts_as_success"])
    with job_folder() as folder:
        host=Host(folder);host.identity(folder,case="wrong")
        rejected=call(host,host.emit,folder)
        if rejected["status"]!="same_job_case_mismatch" or host.actions:
            raise ValueError("Wrong-case input was not refused")
    print(json.dumps(dict(passed=True,success=success,rejected=rejected["status"])))

if __name__=="__main__":main()
