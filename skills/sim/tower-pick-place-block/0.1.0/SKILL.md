# tower-pick-place-block 0.1.0

[English](SKILL.en.md)

单手块体获取/承载/放置

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/skills.py) (`pick_place_block`) · [证据](evidence/validation.json)

## 输入与单位

- rt 包含 env、motion、scene、calibration、table、snapshot/read_object、references、held、sha、execute/call；物体世界位姿为 xyz(m),wxyz，抓持参考为 link6 到物体的4×4矩阵，关节 rad、归一化 grip [0,1]。
- pick_place_block(rt,object_id,arm,goal,support_ids=(),allow_table=False,goal_yaw_symmetries=None,return_home=True,task_upright_yaw_free=False)。goal xyz(m),wxyz；支持标签；对称 yaw 度，task upright 允许 yaw 自由。

## 进入条件

- 单臂，required_count=1；若 rt.held=None，plan_acquire 并执行，再固定 capture；已持须由 carry 检查身份/参考。原 shape_profile 六顶点三角棱柱使用反馈步 .006m/2°，其他 .012m/4°；对称棱柱 parallel_prism_end_faces。

## 返回与退出条件

- 顺序 acquire/capture（若需）、carry_held_object（protect supports）、release_on_support（单支持或显式桌面）、withdraw_after_release（protect object+supports，home 时全臂；否则当前臂），子回执必须 completed。operation 返回 snapshot，SkillCall 返回父记录。
- Runtime.call 使用 SkillCall，回执含 skill/version/source_sha256/parameters、mode、status/stage/reason、actions_used/remaining_budget、actual_state、evidence、时间及 postconditions（若有）。SkillInapplicable 记 inapplicable，其他异常 execution_failed；真实 native success 控制异常记录后传播。

## 失败反馈

- 任何子 inapplicable/failed 即父失败，后续阶段不执行；捕获、几何/宿主异常传播到记录。

## 本次离线覆盖

- 合成 acquisition/feedback 与实际释放判据/withdraw 封装，单臂桌面目标 [.1,0,.02]，13 actions completed；.01m lift 使父2动作后失败。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实获取、IK、保载、形状策略、接触和层级任务。

## 优点

- 复用 S1 子调用、固定参考与支持保护，逐段拒绝。

## 局限性

- 本次保留实际 S1/S2 源码分支、SkillCall 记录（mode=offline-mock-contract）或编排，以合成 Runtime/证书/动作及回读替代原宿主及规划器；completed 仅是 Mock 契约。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-pick-place-block/0.1.0/example.py
python -B -O skills/sim/tower-pick-place-block/0.1.0/example.py
```
