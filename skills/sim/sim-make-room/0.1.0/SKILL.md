# sim-make-room 0.1.0

[English](SKILL.en.md)

为世界 TCP 候选移动底座

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`make_room`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- make_room(ctx,poses,arms=None,path=False)：poses 为世界 4×4 TCP 位姿候选/路径组，arm 列表可选，path 指示路径可达检查。原 Base.make_room 另有 need,touch,relocate,evaluate；公开 wrapper 未暴露它们。

## 进入条件

- braced 时拒绝；无 base 时直接返回；base_for 提议可达余量底座 (x,y m,yaw rad)；无 chosen 返回。原 BASE_TOLERANCE=(.005m,1°)，起末位移/转角均小于两倍时跳过。

## 返回与退出条件

- drive 选择原地转、前/后走、再转；base_route 先实测姿态试全机器人/负载路径，失败 ready 空臂后重试。每 waypoint 按阈值 move_base，记录 room/route/relocated，返回 None。

## 失败反馈

- braced 或无清晰路线 ctx.fail；无基地/无候选/微小移动返回 None 不保证可达；执行失败传播。

## 本次离线覆盖

- 真实 Base.make_room/drive，合成 base_for x=.1m，right/path=true、一次 .1m 直行；braced 拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实底座导航、全负载扫掠和可达。

## 优点

- 原路径失败空臂 ready 重试，支撑状态禁止底座移动。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- base_for/base_route/move_base 是 Stub。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-make-room/0.1.0/example.py
python -B -O skills/sim/sim-make-room/0.1.0/example.py
```
