# sim-arm-ready 0.1.0

[English](SKILL.en.md)

空手臂返回 ready 位姿

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`ready`) · [证据](evidence/validation.json)

## 输入与单位

- ready(ctx) 调 ctx.skills().ready()，Base 持有 arms、held、solvers、model.q、model.arm_indices、home；home 来自原 robot ready keyframe/初始关节值（rad）。

## 进入条件

- 仅未 held 的臂；复制当前 q，只替换该臂 indices，其他臂/共享 torso 保持。READY_TOLERANCE=.05 rad，偏差≥此值需 RRTConnect。

## 返回与退出条件

- solver.move_to_pose_with_RRTConnect(None,goals=[goal])；PlanningFailed 时 ctx.note('not ready',arm,reason) 并跳过该臂开手，成功或已到位则 open_gripper()；返回 None。

## 失败反馈

- 计划失败记录并继续，不保证所有空臂最后 ready；其他异常传播。

## 本次离线覆盖

- 合成 left held、q=[.2,.3]，只 right 目标 [.2,0] 并开手；Stub PlanningFailed 时无 opening、记录 not ready。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实 ready keyframe、完整 RRTConnect/碰撞、安全/trace。

## 优点

- 保留持物臂、其他轴与失败时手开度保护。

## 局限性

- 例程使用固定 SHA-256 的归档实际公开入口及所选 MotionSolver/Base/Motion 方法；原 planner 与物理 ctx 为 Stub，trace=None。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/sim-arm-ready/0.1.0/example.py
python -B -O skills/sim/sim-arm-ready/0.1.0/example.py
```
