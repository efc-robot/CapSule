"""Rank three bowl locations with the original distance proxy."""
import json
from skill import call

def main():
    objects={"bowl0":[0.,0.],"bowl1":[.3,0.],"bowl2":[.6,0.]}
    arms={"left":[0.,0.],"right":[.6,0.]}
    result=call(objects,arms)
    if (result["bottom"]!="bowl1" or result["transfer_plan"]!=[["bowl0","bowl1"],["bowl2","bowl0"]]
            or result["reference_arms"]["bowl1"]["arm"]!="left" or result["reachability_or_collision_guaranteed"]):
        raise ValueError("Order differs")
    try:call(objects,{"left":[float("nan"),0]})
    except ValueError as exc:
        if str(exc)!="finite XY pairs required":raise
        rejected=str(exc)
    else:raise ValueError("Nonfinite location accepted")
    print(json.dumps(dict(passed=True,bottom=result["bottom"],plan=result["transfer_plan"],references=result["reference_arms"],rejected=rejected)))

if __name__=="__main__":main()
