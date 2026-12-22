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
        host=Host(folder)
        with np.load(ASSETS/"handover_prior_415_490.npz") as prior:
            host.tools["left_arm"]=prior["entry_left"].copy()
            host.tools["right_arm"]=prior["entry_right"].copy()
            i=int(np.nonzero(prior["rows"]==466)[0][0])
            target_right=np.eye(4);target_right[0,3]=.15
            held_left=np.linalg.solve(matrix(prior["left"][i]),matrix(prior["right"][i])@target_right)
        host.tiles[BONUS].value=pose(matrix(host.tools["left_arm"])@held_left)
        pickup=folder/"mahjong_bonus_pickup";pickup.mkdir()
        (pickup/"first_grasp_reference.json").write_text(json.dumps(dict(original_row=397,reset_allowed=False,
            object_in_left_link6=held_left.tolist())))
        (pickup/"result.json").write_text(json.dumps(dict(status="bonus_pickup_lift_observed",
            pickup_reference_certified_by_lift=True,extra=dict(endpoint=dict(objects={BONUS:dict(position=host.tiles[BONUS].value[:3].tolist())})))))
        right_ref=[None]
        def follow(stage):
            row=int(stage.split("_")[-1])
            if row<469:
                host.tiles[BONUS].value=pose(matrix(host.tools["left_arm"])@held_left)
                if row==466:right_ref[0]=np.linalg.solve(matrix(host.tools["right_arm"]),matrix(host.tiles[BONUS].value))
            else:
                host.tiles[BONUS].value=pose(matrix(host.tools["right_arm"])@right_ref[0])
        host.on_action=follow
        result=call(host,host.emit,folder)
        if result["status"]!="right_only_physical_carry_observed" or not result["right_only_physical_carry_verified"] or result["counts_as_success"]:
            raise ValueError("Synthetic handover differs: "+str(result["status"])+" "+str(result.get("extra")))
        ref=json.loads((folder/"mahjong_bonus_handover/receiver_reference_certified.json").read_text())
        if ref["reference_original_row"]!=466 or ref["verified_original_row"]!=489 or ref["reset_allowed"] is not False:
            raise ValueError("Receiver reference differs")
        success=dict(status=result["status"],actions=result["actions"],reference_row=466,verified_row=489,
                     counts_as_success=result["counts_as_success"])
    with job_folder() as folder:
        host=Host(folder)
        rejected=call(host,host.emit,folder)
        if rejected["status"]!="missing_pickup_fixed_reference_or_result" or host.actions:
            raise ValueError("Missing provenance was not refused")
    print(json.dumps(dict(passed=True,success=success,rejected=rejected["status"])))

if __name__=="__main__":main()
