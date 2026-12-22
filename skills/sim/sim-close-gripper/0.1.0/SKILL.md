# sim-close-gripper 0.1.0

[English](SKILL.en.md)

关闭模拟夹爪

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`close_gripper`) · [证据](evidence/validation.json)

## 输入与单位

- close_gripper(ctx,arm)：ctx.solver(arm)，宿主臂名；无 gap 参数。

## 进入条件

- 有效 context/solver 与 arm，原 MotionSolver.close_gripper 调用 gripper(0.)，.6 s 控制时间、25 Hz。

## 返回与退出条件

- gap=0 m，不触发仅正 gap 的近似开度分支，发送15次 ctx.step({arm.name+'_gripper':[[0.]]})；返回 None，trace 启用时记录。

## 失败反馈

- 宿主/臂异常传播；没有物体、接触或载荷成功验收。

## 本次离线覆盖

- Mock right 15个零开度命令；不存在 arm KeyError。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实夹持反馈/力、安全/trace。

## 优点

- 固定关闭目标复用原周期命令。

## 局限性

- 例程使用固定 SHA-256 的归档实际公开入口及所选 MotionSolver/Base/Motion 方法；原 planner 与物理 ctx 为 Stub，trace=None。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/sim-close-gripper/0.1.0/example.py
python -B -O skills/sim/sim-close-gripper/0.1.0/example.py
```
