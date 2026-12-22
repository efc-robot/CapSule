# toast-screened-trajectory-replay 0.1.0

[中文](SKILL.md)

Screened trajectory replay and endpoint tracking

`experimental` · `adapter-required` · `offline-mock-contract`

[Manifest](skill.yaml) · [Entry](skill.py) · [Archived source](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/toast/screened_motion_v82.py) (`execute_replay`) · [Evidence](evidence/validation.json)

## Inputs and units

- expert, robot, target (4×4 world TCP goal, m), result (status/position in rad), screened six-axis start rad, stage label. expert.rm.get_joint(robot)[0], plan_ee(0,robot.arm_name,result=result), record/execute/tool_pose callbacks.

## Preconditions

- Calls validate_replay: Success, 1..1400×6 finite trajectory, drift≤.001 rad and first delta≤.05 rad.

## Results and exit conditions

- Records live_screen_replay_v82 (replanned=false,collision_clearance_certified=false), execute(list(plan_ee(...))); measure actual TCP translation norm(m) and trace-based rotation error(rad), record live_screen_tracking_v82; return None when position<.005 and angle<.06, otherwise at most 40 batches of ten empty actions and 41 observations.

## Failure modes

- Start-check rejection; nonfinite tracking live_screen_tracking_nonfinite, exhausted waits live_screen_tracking_failed; host errors propagate.

## Offline coverage

- Mock initial error .05 m, trajectory batch then ten empty actions converge, execute sizes [1,10]; persistent error rejects after 40 wait batches.

## Untested scope

- Actual Isaac Sim/RoboDojo host, dynamics, contacts, camera/joint sensing and task loop remain untested.
- Actual execution timing, collision, tool tracking, controller and task.

## Strengths

- Reuses screened trajectory and gates exit on reported tool pose.

## Limitations

- Coverage is limited to these synthetic host callbacks, input checks and result contract.
- Does not replan or certify full collision clearance.

## Offline execution

From the repository root with Python 3.12 and requirements-dev.txt / requirements-compute.txt installed. The example uses synthetic inputs or local mock hosts; explicit checks also run under optimized Python.

```sh
python -B skills/sim/toast-screened-trajectory-replay/0.1.0/example.py
python -B -O skills/sim/toast-screened-trajectory-replay/0.1.0/example.py
```
