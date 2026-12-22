"""Evaluate one wrist-servo decision using synthetic reading-shaped inputs."""
import json
import math
from dataclasses import asdict
from types import SimpleNamespace
from skill import call


def main():
    cfg=dict(gap_min_px=6.,center_px=17.,edge_off_mm=4.,level_rad=.024,tilt_step_rad=.034,
             close_below_mm=18.,work_height_mm=16.4,servo_gain=.35,servo_bound_high_mm=2.,
             servo_bound_low_mm=1.,bound_switch_mm=27.,descend_max_mm=3.,
             recover_side_mm=1.5,recover_up_mm=1.5)
    def reading(px=0.,gap=12.,dx=0.):
        return SimpleNamespace(px=px,gap_px=gap,dx_mm=dx,projected_mm=dx,edges_mm=[dx],scale=2.)
    centered=[reading(),reading()]
    close=call(centered,[17.,17.],[0.,0.],cfg)
    down=call(centered,[20.,18.],[0.,0.],cfg)
    servo=call([reading(20.,8.,10.),reading()],[30.,30.],[.05,-.02],cfg)
    recover=call([reading(-20.,5.),reading()],[30.,30.],[0.,0.],cfg)
    unclear=call([reading(-20.,5.),reading(20.,5.)],[30.,30.],[0.,0.],cfg)
    if close.stage!="close" or down.stage!="down" or not (down.dz_mm[0]==-3. and math.isclose(down.dz_mm[1],-1.6)):
        raise ValueError("close/descent decision mismatch")
    if not (servo.stage=="servo" and servo.kind=="gap_small" and servo.dx_mm==[1.,0.]
            and servo.tilt_rad==[.034,-.02] and servo.dz_mm==[0.,0.]):
        raise ValueError("clearance-limited servo mismatch")
    if not (recover.stage=="recover" and recover.dx_mm==[-1.5,0.] and recover.dz_mm==[1.5,0.]
            and recover.kind=="gap_small" and unclear.stage=="reobserve" and unclear.kind=="unclear"):
        raise ValueError("clearance recovery mismatch")
    outcomes={k:asdict(v) for k,v in dict(close=close,down=down,servo=servo,recover=recover,unclear=unclear).items()}
    print(json.dumps(dict(passed=True,decisions=outcomes)))


if __name__ == "__main__":
    main()
