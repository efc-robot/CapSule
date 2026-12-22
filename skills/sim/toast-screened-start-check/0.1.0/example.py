"""Check a finite screened six-joint trajectory and rejection limits."""
import json
from skill import call

def main():
    result=dict(status="Success",position=[[.02]*6,[.03]*6])
    value=call([.001]*6,[0.]*6,result)
    if value!=(.001,.019):
        raise ValueError("Screened start metrics differ")
    rejected=[]
    for current,screened,record,reason in [
        ([.0011]*6,[0.]*6,result,"live_screen_replay_start_mismatch"),
        ([0.]*6,[0.]*6,dict(status="Success",position=[[.051]*6]),"live_screen_replay_start_mismatch"),
        ([0.]*6,[0.]*6,dict(status="Failed",position=[[0.]*6]),"live_screen_replay_invalid")]:
        try:call(current,screened,record)
        except RuntimeError as exc:
            if str(exc)!=reason:raise
            rejected.append(str(exc))
        else:raise ValueError("Invalid replay accepted")
    print(json.dumps(dict(passed=True,drift=value[0],first_delta=value[1],rejected=rejected)))

if __name__=="__main__":main()
