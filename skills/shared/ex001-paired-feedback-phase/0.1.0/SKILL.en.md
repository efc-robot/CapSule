# ex001-paired-feedback-phase 0.1.0

[中文](SKILL.md)

Choose how far to advance a dimensionless common dual-arm transport phase using observed progress and relative separation error.

Entry · `skill.py:call(previous, candidate, progress, length, error)`

Status · `partial`, `offline-verified`
[Manifest](skill.yaml) · [Entry source](skill.py) · [Archived function](../../../../archive/source/65-real/paired_feedback_lean.py) (`choose_phase`) · [Evidence](evidence/validation.json)

## Inputs and units

- previous, candidate: dimensionless phases with 0 ≤ previous ≤ candidate ≤ 1; the caller proposes the next phase.
- progress: signed projection of mean TCP displacement along segment direction (m); length: segment displacement norm (m); error: norm of relative TCP separation error (m).

## Preconditions

- Finite scalars in the stated range, length positive and error nonnegative. The original run enforces .001 < length < .32 m and computes progress/error from paired kinematics; choose_phase itself does not validate inputs.

## Return and postconditions

- Returns a scalar phase: if error ≥ .008 m, return previous; otherwise cap=(max(progress,0)+.009)/length. If smooth(candidate) ≤ cap return candidate, if smooth(previous) ≥ cap return previous; otherwise perform 14 bisections and return lower feasible phase. smooth(u)=u³(10+u(−15+6u)).

## Failure feedback

- A hold is returned as previous, not an exception. Invalid input is not screened (zero length can divide by zero).

## Verified offline coverage

- Four synthetic cases: exactly .008 m error holds .2; reachable candidate .6; cap .5 bisection from [0,1] yields .5; negative progress with cap below previous holds .4.

## Untested scope

- Paired FK/Jacobian correction, gripper readback, tracking deadlines, collision/force checks and native robot/simulator transport.

## Strengths

- Deterministic bounded phase advancement for valid inputs; no motion or clock access in the selected function.

## Limitations

- Only phase selection. The original run owns joint/trajectory limits, kinematics, checks and callbacks. Invalid phase ranges are a caller error.

## Offline run

From the repository root, use Python 3.12 with requirements-dev.txt and requirements-compute.txt installed. The example constructs synthetic data and explicitly checks the results.

```sh
python -B skills/shared/ex001-paired-feedback-phase/0.1.0/example.py
python -B -O skills/shared/ex001-paired-feedback-phase/0.1.0/example.py
```

The entry checks the public archive SHA-256 through capsule_loader, with scoped module aliases and import paths restored after invocation.
