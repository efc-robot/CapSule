# tower-place-board-bimanual 0.1.0

[English](SKILL.en.md)

双臂板体放置与双支撑

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`place_board_bimanual`) · [证据](evidence/validation.json)

## 输入与单位

- rt 包含 env、motion、scene、calibration、table、snapshot/read_object、references、held、sha、execute/call；物体世界位姿为 xyz(m),wxyz，抓持参考为 link6 到物体的4×4矩阵，关节 rad、归一化 grip [0,1]。
- place_board_bimanual(rt,object_id,arms,goal,support_ids,return_home=True)：两臂、两支持、goal 世界 xyz(m),wxyz。

## 进入条件

- len(arms)=2且不同，len(support_ids)=2；_pick_place 设置 required_count=2、allow_table=False、goal_yaw_symmetries=[0,180]度、observed_object_feedback=True、步 .006m/2°。支持 id 唯一由 support_report 进一步检查。

## 返回与退出条件

- 若未持先 acquire/capture；carry 保护两个支持、共同对象反馈，release 双支撑后开手，withdraw 保护板/两支持，再返回 snapshot 的父记录。
- Runtime.call 使用 SkillCall，回执含 skill/version/source_sha256/parameters、mode、status/stage/reason、actions_used/remaining_budget、actual_state、evidence、时间及 postconditions（若有）。SkillInapplicable 记 inapplicable，其他异常 execution_failed；真实 native success 控制异常记录后传播。

## 失败反馈

- 臂数/重复臂、支持数量非法在调用 rt.call 前抛 SkillInapplicable；子拒绝停止父，后续阶段不执行。

## 本次离线覆盖

- 合成双臂/板双支撑，实际支持几何与9步 release、两阶段撤离，14 actions completed、goal [0,0,.05]；重复臂拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实双臂同步、夹持、板体滑移、支撑稳定与任务。

## 优点

- 双参考共对象与双支撑释放契约，板心投影由支持判据确认。

## 局限性

- 本次保留实际 S1/S2 源码分支、SkillCall 记录（mode=offline-mock-contract）或编排，以合成 Runtime/证书/动作及回读替代原宿主及规划器；completed 仅是 Mock 契约。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-place-board-bimanual/0.1.0/example.py
python -B -O skills/sim/tower-place-board-bimanual/0.1.0/example.py
```
