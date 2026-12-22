# sim-place-held-in-region 0.1.0

[English](SKILL.en.md)

在指定区域放置已持物体

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`place`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- place(ctx,obj,region,*,arm=None,near=None,keep_out=(),clearance=.01,above=.08,step=None,margin=None,orientation=None,turns=8)。region=(frame,low,high)：世界4×4 frame 的 z=0 平面与局部 XY 矩形(m)，可有第四项语义 support/COM/maximum_height；near 世界点(m)，keep_out 矩形或世界 N×3 凸体；clearance/above/step/margin m，turns 每位置 yaw 候选上限。

## 进入条件

- arm 或 holding(obj) 必持目标；orientation None 保持倾角，upright 最长轴、flat 最短轴平行面法线，insert 枚举机身轴。默认 step=.02,marg=.01m；upright 更细 step、margin 2mm。候选须 footprint/keep_out/持形和规划可达。

## 返回与退出条件

- 原 Placing.place 选择区域候选、put_down，检查插入/平放条件，按 orientation release（upright/insert 垂直；flat 后退再上），hold .3s，必要时检查容器支持。返回 arm,spot（世界齐次 [x,y,z,1]）,object（实际物体4×4），flat 可含 release_clearance_m。

## 失败反馈

- 未持物 ValueError，无可用位置或不兼容持形、失持/支持不符由 Unreachable/ExpertFailed；其他异常传播。

## 本次离线覆盖

- 真实公开 wrapper 向 Stub place 转发 orientation=upright、clearance=.01、above=.08、turns=8；返回合成 spot [.05,.02,0,1]，未持物拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实区域/支撑、取样、插入、接触和释放。

## 优点

- 完整传递区域几何/姿态/避让及 release 参数。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- Placing.place 的候选与执行为 Stub，未验证真实放置。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-place-held-in-region/0.1.0/example.py
python -B -O skills/sim/sim-place-held-in-region/0.1.0/example.py
```
