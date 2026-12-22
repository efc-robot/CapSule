"""Map metric synthetic depth to uint8 three-channel greyscale."""
import json
import numpy as np
from skill import call

def main():
    value=call(np.array([[0.,.5,1.],[2.,3.,-1.]]))
    if value.shape!=(2,3,3) or value.dtype!=np.uint8 or value[:,:,0].tolist()!=[[0,205,155],[55,55,0]] or not np.all(value==value[:,:,:1]):
        raise ValueError("Depth image differs")
    custom=call(np.array([[.5,1.]]),far=1.)
    if custom[:,:,0].tolist()!=[[155,55]]:
        raise ValueError("Custom far mapping differs")
    print(json.dumps(dict(passed=True,grey=value[:,:,0].tolist(),dtype=str(value.dtype),shape=list(value.shape),custom=custom[:,:,0].tolist())))

if __name__=="__main__":main()
