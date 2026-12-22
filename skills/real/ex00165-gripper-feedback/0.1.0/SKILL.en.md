# ex00165-gripper-feedback 0.1.0

[中文](SKILL.md)

Paired load-hold feedback loop

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/65-real/paired_feedback_lean.py) (`run`) · [Evidence](evidence/validation.json)

## Inputs and units

- req['path'] is N×2×6 joint angles in rad, N=2..15, left/right order; req['chains'] has two common-frame FK descriptions: base 4×4, fixed 6×4×4, axes 6×3, tcp 3-vector (metres). speed_mps is m/s; grip=[min,max] in rad.
- current() returns actual (2×6), grips (two readings), and an unused third value; send(command) receives a 2×6 rad command; stamp(event,**fields) records; require(ok,reason) must raise on false.

## Preconditions

- Finite path within 0.001 rad margin of lower [-2.7925,0,-2.7925,-1.5708,-1.5708,-1.9199] and upper [2.7925,3.6652,0,1.5708,1.5708,1.9199]; 0.012≤speed≤0.10; 0.30<grip_min<grip_max<0.68; initial joint deviation <0.035 rad.
- Nominal relative hand displacement variation <5 mm; mean TCP segment displacement 0.001<length<0.32 m. Live caller supplies independent scene, collision, controller and session checks.

## Results and exit conditions

- Each cycle checks grip interval, relative error <12 mm, orientation drift <0.057 rad, joint following <0.075 rad; phase is limited by progress/error, with damped Jacobian correction. Commands stay inside hard bounds. Completion requires u≥0.9999, progress error <5.5 mm and relative error <5 mm.
- Returns None; paired_sample records segment,u,tcp,relative_error,grip; paired_endpoint records segment,q,target,relative_error,tcp,grip. TCP/error in metres.

- Per-segment duration=max(.42,1.85×length/speed,1.85×max joint change/.30) in seconds, deadline 2.5×duration+1.75 s; relative error≥8 mm holds phase, cap=(max(progress,0)+.009)/length. Damping .006, correction clipped to ±.022 rad per joint, nominal loop interval .036 s; require rejects failed conditions.

## Failure modes

- A rejected require stops the loop; tracking timeout with relative error <6 mm and joint error <0.032 rad raises PairedPacePause, otherwise RuntimeError. Callback failures propagate.

## Offline coverage

- Ideal synthetic FK, clock and feedback: both arms go from [0,.5,-.5,0,0,0] to first joint .02 rad, 13 commands, relative error [0,0,0]; grip=.3 rejects with hold changed and zero commands.

## Untested scope

- Calibrated FK/control timing, timeout/slip, load, collision, gripper and physical transport; hardware/simulation.

## Strengths

- Explicit feedback, ongoing grip, relative-pose and joint-envelope checks.

## Limitations

- Requires live current/send/stamp/require adapters; ideal tracking fixture does not establish physical hold.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses only synthetic inputs or local mocks, with explicit checks.

```sh
python -B skills/real/ex00165-gripper-feedback/0.1.0/example.py
python -B -O skills/real/ex00165-gripper-feedback/0.1.0/example.py
```
