# mahjong-reveal-targets 0.1.0

[中文](SKILL.md)

Reveal matching targets from measured entry

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/__init__.py) (`reveal_tiles`) · [Evidence](evidence/validation.json)

## Inputs and units

- reveal_tiles(env,emit_action,last_command,targets): two or three distinct semantic hand labels, previous native command; reads all14 world xyz(m),wxyz poses and target linear/angular velocity (m/s,rad/s).
- env_idx=0, world xyz(m),wxyz pose, six-joint radians, normalized grip [0,1]. emit_action(command,metadata) advances exactly one native step and owns native reward/recording; live host requires provenance and scene guards.

## Preconditions

- Sort measured X left-to-right; nontarget always Yup<7°, revealed Zup<30°, entry pending targets may temporarily transition. Mean remaining target X<0 selects left_arm else right_arm, use upright nontarget template reference.

## Results and exit conditions

- Retreat/up .05 m first, max24 waits/25 observations, three consecutive target upright or faceup with velocity norms<.02 m/s/<.20 rad/s; then guard exempts only active, eight clearance grip-close steps to0; topple pending in order, three faceup_hold. Motion verifies one action/step, IK/limits/tracking; returns status='revealed',order,last_command.

## Failure modes

- Bad target count/labels ValueError; nontarget tilt, disturbed reveal, unstable entry, Motion/IK/terminal errors propagate; Motion may raise OfficialSuccess.

## Offline coverage

- Two synthetic targets one revealed/one upright, actual26-point prior and ideal host;91 actions,2 settle,8 close,order [mahjong0_0,mahjong0_1]; tilted nontarget zero-action refusal.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual matching, motion settling, physical toppling/collision and reward.

## Strengths

- Measured entry phase, bounded stability observations and protected nontarget guards.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Archive lacks adjacent assets; example resolves published robodojo-mahjong NPZ by actual digest to archived names. Missing enabled_collision_bounds.json is substituted only with explicit synthetic bounds; real runtime requires actual asset data.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/mahjong-reveal-targets/0.1.0/example.py
python -B -O skills/sim/mahjong-reveal-targets/0.1.0/example.py
```
