# tower-carry-held-object 0.1.0

[English](SKILL.en.md)

固定抓持参考的承载移动

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`carry_held_object`) · [证据](evidence/validation.json)

## 输入与单位

- rt 包含 env、motion、scene、calibration、table、snapshot/read_object、references、held、sha、execute/call；物体世界位姿为 xyz(m),wxyz，抓持参考为 link6 到物体的4×4矩阵，关节 rad、归一化 grip [0,1]。
- carry_held_object(rt,object_id,arms,goal,carry_options=None)；goal 世界 xyz(m),wxyz；options 如 protect、goal_yaw_symmetries（度）、feedback_transport_single/observed_object_feedback、feedback_translation_step_m/feedback_rotation_step_deg 等传给规划/反馈。

## 进入条件

- held 必先经真实入口分类/捕获且对象和 arms 与 references 完全匹配；记录受保护支持物原姿态，持参考不可重采。原 Runtime.guard 保护结构≤.002m/2°、持物参考≤.012m/12°。

## 返回与退出条件

- plan_carry 或 plan_observed_transport 取得路径，切分至 physical_hold_lift，更新 path_sha256 执行；实际读回升高≥.018m 才继续。从新 snapshot 反馈/对称或刚体移动重新规划（普通 high≥goal_z+.06m，双臂下降 .0015m/3°，单 .004m/4°）。末目标误差≤.015m/15°，guard 后清保护。
- operation 返回 actual_state,physical_lift_m,position_error_m,angle_error_deg；rt.call 返回记录。
- Runtime.call 使用 SkillCall，回执含 skill/version/source_sha256/parameters、mode、status/stage/reason、actions_used/remaining_budget、actual_state、evidence、时间及 postconditions（若有）。SkillInapplicable 记 inapplicable，其他异常 execution_failed；真实 native success 控制异常记录后传播。

## 失败反馈

- 未持/参考对象不匹配 inapplicable；未达 lift、目标或 guard、规划/证书执行异常 execution_failed。

## 本次离线覆盖

- Stub 证书与合成读回 lift .02m 后目标，2 actions completed；.01m lift 在1动作后拒绝、无 held 零动作 inapplicable。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实 preflight 几何、反馈、对称目标、固定参考与物理承载。

## 优点

- 提升边界先验收后重规划，引用保持固定。

## 局限性

- 本次保留实际 S1/S2 源码分支、SkillCall 记录（mode=offline-mock-contract）或编排，以合成 Runtime/证书/动作及回读替代原宿主及规划器；completed 仅是 Mock 契约。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-carry-held-object/0.1.0/example.py
python -B -O skills/sim/tower-carry-held-object/0.1.0/example.py
```
