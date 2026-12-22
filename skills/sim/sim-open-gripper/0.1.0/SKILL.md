# sim-open-gripper 0.1.0

[English](SKILL.en.md)

打开模拟夹爪

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`open_gripper`) · [证据](evidence/validation.json)

## 输入与单位

- open_gripper(ctx,arm,gap=None)：ctx.solver(arm) 返回 MotionSolver；arm 为宿主臂名；gap 为夹爪垫间距 m，None 走 solver 默认 OPEN_GAP=.08 m。

## 进入条件

- 原 solver.gripper 将 gap clip 到 [0,arm.max_gap]，默认 GRIPPER_TIME=.6 s、CONTROL_HZ=25；需要有效 arm/ctx 与指令步进。

## 返回与退出条件

- 若 gap>0 且 abs(finger_gap−gap)<.002 m，发一步；否则 max(1,round(.6/.04))=15步 ctx.step({arm.name+'_gripper':[[gap]]})；公开入口返回 None。原 traced 在启用 ctx.trace 时记录。

## 失败反馈

- 未知 arm/宿主回调异常传播，原入口不独立验证夹爪是否真的达到开度。

## 本次离线覆盖

- Mock max_gap=.06 m 默认裁剪到.06、15步；当前.02到.021 m 一步；未知臂 KeyError。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 实际夹爪驱动、力学、状态及 trace 记录。

## 优点

- 采用原 solver 间距裁剪、短开度分支与控制周期。

## 局限性

- 例程使用固定 SHA-256 的归档实际公开入口及所选 MotionSolver/Base/Motion 方法；原 planner 与物理 ctx 为 Stub，trace=None。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/sim-open-gripper/0.1.0/example.py
python -B -O skills/sim/sim-open-gripper/0.1.0/example.py
```
