# tower-withdraw-after-release 0.1.0

[English](SKILL.en.md)

释放后的保护性撤离

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`withdraw_after_release`) · [证据](evidence/validation.json)

## 输入与单位

- rt 包含 env、motion、scene、calibration、table、snapshot/read_object、references、held、sha、execute/call；物体世界位姿为 xyz(m),wxyz，抓持参考为 link6 到物体的4×4矩阵，关节 rad、归一化 grip [0,1]。
- withdraw_after_release(rt,arms,protect=(),return_home=True)：arms 臂名，protect 保护结构标签，rt.home 世界工具 ready 位姿，return_home 控制回 home/仅 staging。

## 进入条件

- rt.held is None；读取保护物初始世界 pose。

## 返回与退出条件

- return_home 时先 plan_clear(...return_home=False) 并执行，再从测量状态 plan_clear(home)；否则单 staging。每阶段对保护物位移≤.002m/转角≤2°，末返回 actual_state,protected_structure 每项 stable/position_change_m/angle_change_deg/scope（首末漂移，非3样本稳定）。
- Runtime.call 使用 SkillCall，回执含 skill/version/source_sha256/parameters、mode、status/stage/reason、actions_used/remaining_budget、actual_state、evidence、时间及 postconditions（若有）。SkillInapplicable 记 inapplicable，其他异常 execution_failed；真实 native success 控制异常记录后传播。

## 失败反馈

- 仍持物 inapplicable；保护结构超限/执行失败 execution_failed。

## 本次离线覆盖

- Stub 两阶段撤离2动作稳定；合成 .003m 保护漂移拒绝（1动作）；活动 held 零动作拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实安全撤离、姿态 replanning、搭塔结构物理扰动。

## 优点

- 先垂直清离，再测量后回 home，保护结构门槛。

## 局限性

- 本次保留实际 S1/S2 源码分支、SkillCall 记录（mode=offline-mock-contract）或编排，以合成 Runtime/证书/动作及回读替代原宿主及规划器；completed 仅是 Mock 契约。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-withdraw-after-release/0.1.0/example.py
python -B -O skills/sim/tower-withdraw-after-release/0.1.0/example.py
```
