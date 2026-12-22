# sim-push-object 0.1.0

[English](SKILL.en.md)

沿世界方向推物体

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`push`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- obj 为场景物体名，part/body 可选几何部件，shape/offset 可选显式形状及相对 body 的刚体变换；世界位置和高度为 m，关节/角度参数以 rad 为主。
- push(ctx,obj,part=None,*,direction,distance,arm=None,shape=None,offset=None,body=None)：direction 世界三维方向，distance m，arm 指定或空手候选。

## 进入条件

- 有效 target、非零方向，原 Motion.push 归一化 direction。原实现枚举 push_contacts、按当前物体位移计算剩余 distance，优先无 lift（braced 禁止额外 lift），预接触距 .03m、IK/路径和指尖许可。

## 返回与退出条件

- 原 push 执行闭手接触、世界直线 drag 或 braced push，测物体实际沿方向移动，返回 arm,tilt（向下倾角 rad）,moved（m）。撤离 PlanningFailed 记录 no retreat，仍返回推移结果。

## 失败反馈

- 无可达推移抛 Unreachable；规划/宿主错误传播或按原候选流程处理。入口报告实测 moved，未单独设置最小推移成功门槛。

## 本次离线覆盖

- 实际 wrapper 传 box/right/world +X/.04m，Stub 返回 arm=right、tilt=0、moved=.04；模拟 planner refusal 传播。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实接触候选、方向归一化、IK、压力、实际移动量。

## 优点

- 目标与世界位移接口明确。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- Motion.push 实际规划与运动为 Stub。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-push-object/0.1.0/example.py
python -B -O skills/sim/sim-push-object/0.1.0/example.py
```
