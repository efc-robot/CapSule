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
    import builtins
    from types import SimpleNamespace
    from unittest.mock import patch
    def scenario(valid):
        with archived_assets(),job_folder() as folder:
            host=Host(folder);host.identity(folder)
            calls=[]
            def pickup(env,emit,out):
                calls.append("pickup")
                return dict(status="bonus_pickup_lift_observed",pickup_reference_certified_by_lift=True)
            def handover(env,emit,out,pickup_subdir):
                calls.append("handover")
                dest=out/"mahjong_bonus_handover";dest.mkdir()
                (dest/"receiver_reference_certified.json").write_text(json.dumps(dict(
                    status="right_only_physical_carry_observed",reset_allowed=False,verified_native_step=host.take_action_cnt[0] if valid else 0)))
                (dest/"physical_transfer_verification.json").write_text(json.dumps(dict(right_only_carry_verified=True)))
                return dict(status="right_only_physical_carry_observed",right_only_physical_carry_verified=True)
            def place(env,emit,out,ref,job):
                calls.append("place")
                if job!="synthetic-job":raise ValueError("Wrong job")
                return dict(status="synthetic-placement-returned")
            original=builtins.__import__
            def imported(name,globals=None,locals=None,fromlist=(),level=0):
                if level==1 and name=="bonus_pickup":return SimpleNamespace(run_bonus=pickup)
                if level==1 and name=="bonus_handover":return SimpleNamespace(run_handover=handover)
                # Package initialization also imports place; both import sites use run_place.
                if level==1 and name=="place":return SimpleNamespace(run_place=place)
                return original(name,globals,locals,fromlist,level)
            with patch.object(builtins,"__import__",imported):
                result=call(host,host.emit,folder)
            expected=["pickup","handover","place"] if valid else ["pickup","handover"]
            status="bonus80_sequence_returned" if valid else "receiver_certificate_invalid"
            if calls!=expected or result["status"]!=status or result["counts_as_success"] or host.actions:
                raise ValueError("Suffix sequencing differs")
            return dict(status=status,calls=calls,counts_as_success=result["counts_as_success"])
    print(json.dumps(dict(passed=True,success=scenario(True),rejected=scenario(False))))

if __name__=="__main__":main()
