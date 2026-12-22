# sim-tcp-world-displacement 0.1.0

[English](SKILL.en.md)

世界系 TCP 直线位移

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`move_by_displacement`) · [证据](evidence/validation.json)

## 输入与单位

- move_by_displacement(ctx,arm,x=0.,y=0.,z=0.,drag=None,least=1.)：世界位移 m，drag 可选 (object,body) 由持物部件带动，least 最小可接受比例，ctx.skills().move_by_displacement(arm,(x,y,z),drag,least)。

## 进入条件

- 原 Motion 获取 solver、held 支撑与拖动/riders/contacts，设置 constraint_arrival；straight 先整段 screw，若失败尝试 stow 等，允许时 PARTIALS (.75,.5,.25)≥least，后续 torso 路径。需实际 planner/几何。

## 返回与退出条件

- 返回实际 straight 子调用的完成比例；finally 恢复原 constraint_arrival、释放 drag/rider 临时许可及持物支持许可。无 drag 不需要这类权限。

## 失败反馈

- 规划/宿主错误传播；least 为计划选项门槛，公开 wrapper 未单独验证所有输入。

## 本次离线覆盖

- 合成位移 [.04,0,-.02] m、least=.5，Stub straight 返回.75；拒绝规划时原 constraint_arrival restored。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真正 screw/RRT、拖动与 rider/支撑许可、碰撞/轨迹与 trace。

## 优点

- 原方法在退出及异常时恢复约束，返回部分移动比例。

## 局限性

- 例程使用固定 SHA-256 的归档实际公开入口及所选 MotionSolver/Base/Motion 方法；原 planner 与物理 ctx 为 Stub，trace=None。
- 示例只覆盖无 drag 路径；.75 是 Stub 规划反馈。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/sim-tcp-world-displacement/0.1.0/example.py
python -B -O skills/sim/sim-tcp-world-displacement/0.1.0/example.py
```
