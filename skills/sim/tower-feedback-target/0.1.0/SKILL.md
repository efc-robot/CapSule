# tower-feedback-target 0.1.0

[English](SKILL.en.md)

按对象和工具运动限制选短目标

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/feedback_target.py) (`bounded_target`) · [证据](evidence/validation.json)

## 输入与单位

- bounded_target(actual,goal,tools,references,spacing,degrees)：actual/goal 世界对象 4×4；tools[arm] 世界 xyz(m),wxyz；references[arm] link6→object 4×4；spacing m、degrees 度。

## 进入条件

- 有效有限刚体位姿、可逆参考、各臂 tools 对应，正 spacing/degrees。原函数未全面检查这些输入。

## 返回与退出条件

- nominal=min(1,spacing/max(distance,1e-12),deg2rad(degrees)/max(angle,1e-12))；位置插值与旋转 SLERP，按 target@inv(ref) 得臂末目标；ratio 为所有物体/工具平移、旋转相对上限的最大值。若 nominal ratio>1+1e-12 且起点 ratio≤限，26次二分返回可行较小比例 tool_limited_short_target；起点已超则保留 nominal，mode existing_subdivision_for_pair_recovery；否则 full_short_target。
- 返回 (target 4×4,dict mode,nominal_fraction,selected_fraction,maximum_motion_limit_ratio,translation_limit_m,rotation_limit_deg)。

## 失败反馈

- 格式/奇异矩阵或非法旋转可能抛 NumPy/SciPy 异常；recovery 模式明确由现有后续细分处理，不能把 ratio>1 称为满足界限。

## 本次离线覆盖

- 合成 .2m 平移/limit .1m 得 fraction=.5；90°旋转且工具偏置1m 得 .06368853、ratio .99999998；起始工具偏移过限进入 recovery。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实姿态误差、路径重规划及/双手协调执行。

## 优点

- 每只持物手的限制与对象步长共同参与缩短目标。

## 局限性

- 仅目标插值，不保证后续 IK/碰撞；recovery 分支需现有细分。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-feedback-target/0.1.0/example.py
python -B -O skills/sim/tower-feedback-target/0.1.0/example.py
```
