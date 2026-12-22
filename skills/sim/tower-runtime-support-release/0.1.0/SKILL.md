# tower-runtime-support-release 0.1.0

[English](SKILL.en.md)

实际支撑口径的运行时释放

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`release_on_support`) · [证据](evidence/validation.json)

## 输入与单位

- rt 包含 env、motion、scene、calibration、table、snapshot/read_object、references、held、sha、execute/call；物体世界位姿为 xyz(m),wxyz，抓持参考为 link6 到物体的4×4矩阵，关节 rad、归一化 grip [0,1]。
- release_on_support(rt,object_id,support_ids,required_count=1,allow_table=False)；support_ids 对应 scene 真实物体，table_height 可从 rt.table。

## 进入条件

- rt.held 必等于 object_id；active_arms/grips 存在。原 release_impl 调 support_report，实际支撑不成立时禁止开手；允许桌面只在 allow_table。

## 返回与退出条件

- release_phase=True，暂结束 hold guard，6步将各闭合命令线性至1，3次 observation action（默认）收样本；再次 support_report 和 stability_report，后置支持且稳定才 postconditions_met；finally release_phase=False，清 held/references 并恢复 rt.guard 再检查结果。
- operation 返回 actual_state,release（support_before, support_after,stability,postconditions_met,samples），rt.call 记录。
- Runtime.call 使用 SkillCall，回执含 skill/version/source_sha256/parameters、mode、status/stage/reason、actions_used/remaining_budget、actual_state、evidence、时间及 postconditions（若有）。SkillInapplicable 记 inapplicable，其他异常 execution_failed；真实 native success 控制异常记录后传播。

## 失败反馈

- 不持目标 inapplicable，未支撑 RuntimeError（开手前），不稳定/释放后支撑失败 execution_failed（已可能开手/清参考）。

## 本次离线覆盖

- 真实 support_release/support/stability，Stub 桌面、开手及回读，6+3=9 actions、grip1、held清空；悬空 .1m 时零动作拒绝且 held 仍保留。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实物体支撑、力、开手运动与释放稳定。

## 优点

- 在打开前与后置均核验支持，独立样本稳定性。

## 局限性

- 本次保留实际 S1/S2 源码分支、SkillCall 记录（mode=offline-mock-contract）或编排，以合成 Runtime/证书/动作及回读替代原宿主及规划器；completed 仅是 Mock 契约。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-runtime-support-release/0.1.0/example.py
python -B -O skills/sim/tower-runtime-support-release/0.1.0/example.py
```
