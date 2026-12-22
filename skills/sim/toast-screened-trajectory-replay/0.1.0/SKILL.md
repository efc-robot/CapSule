# toast-screened-trajectory-replay 0.1.0

[English](SKILL.en.md)

筛选轨迹执行和末端跟踪

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/toast/screened_motion_v82.py) (`execute_replay`) · [证据](evidence/validation.json)

## 输入与单位

- expert、robot、target（4×4 TCP 世界刚体目标，位置 m）、result（status/position，关节 rad）、start 已筛选六轴 rad、stage 记录标签。expert.rm.get_joint(robot)[0]、plan_ee(0,robot.arm_name,result=result)、record/execute/tool_pose 回调。

## 进入条件

- 调用 validate_replay，Success、1..1400×6 有限轨迹，起点漂移≤.001 rad、首点差≤.05 rad。

## 返回与退出条件

- 记录 live_screen_replay_v82（replanned=false、collision_clearance_certified=false），execute(list(plan_ee(...)))；每次测实际 TCP translation norm(m) 与 trace 旋转误差(rad)，记录 live_screen_tracking_v82，position<.005 且 angle<.06 返回 None；否则最多40批各10个空动作，再测，共41次观察。

## 失败反馈

- 起点校验拒绝；非有限跟踪 live_screen_tracking_nonfinite，等待耗尽 live_screen_tracking_failed；宿主异常传播。

## 本次离线覆盖

- Mock 初次误差 .05 m，执行一批轨迹后10空动作收敛，execute sizes [1,10]；持续不收敛40批后拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实执行时间、碰撞及工具跟踪、控制器/任务。

## 优点

- 复用预筛选轨迹并以真实返回位姿控制退出。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 自身不重新规划或认证完整碰撞。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/toast-screened-trajectory-replay/0.1.0/example.py
python -B -O skills/sim/toast-screened-trajectory-replay/0.1.0/example.py
```
