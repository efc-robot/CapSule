# sim-slide-to-table-edge 0.1.0

[English](SKILL.en.md)

压力拖移到可抓桌边

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`slide_to_edge`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- slide_to_edge(ctx,obj,part=None,*,arm=None,body=None)：公开入口通过 target(obj,part,body=body) 及 arm 调 ThinPicking.slide_to_edge；底层 height=.1m，使用实际桌边/物体几何。

## 进入条件

- 选择空手臂或指定 arm、table_edges 和 PreparationSearch；每次 _slide_segment 求实材压力与支持/扫掠，已有 prepared 保留边/落点。

## 返回与退出条件

- 初始预算 ceil(remaining_command_m/budget_span_m)+1，累积 segments；测 overhang_m≥required_overhang_m 且 _edge_grasp_available 才返回含 segments 的结果（arm,edge,overhang 等）。达到预算未通过时最多 MAX_REGRASPS=2 重试，按剩余 travel 增 max(1,ceil(...))。

## 失败反馈

- 不足 overhang 的预算耗尽 ctx.fail；搜索/规划/压力失败传播。

## 本次离线覆盖

- 实际 ThinPicking.slide_to_edge 循环，Stub 两段 overhang .02m 达标；持续 0m 的7段后拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实压力、接触材质、表面支持与后续边缘 IK。

## 优点

- 每段重观测而非直接信任计划距离，有限预算。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- _slide_segment、_edge_grasp_available 和搜索为 Stub。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-slide-to-table-edge/0.1.0/example.py
python -B -O skills/sim/sim-slide-to-table-edge/0.1.0/example.py
```
