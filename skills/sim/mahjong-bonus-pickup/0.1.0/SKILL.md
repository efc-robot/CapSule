# mahjong-bonus-pickup 0.1.0

[English](SKILL.en.md)

三牌揭示后的左臂 bonus 拾取

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/bonus_pickup.py) (`run_bonus`) · [证据](evidence/validation.json)

## 输入与单位

- run_bonus(env,emit_action,out)：env.kong 给目标标签，robot_manager、layout_manager、奖励、步数/预算；out 为同 job 输出目录，含 identity.json、suffix_actions.jsonl、bonus_collision_equivalence.json。使用已记录行380..414姿态与夹持先验。
- env_idx=0，世界位姿 xyz(m),wxyz，6轴关节 rad，grip 为原生归一化 [0,1]。emit_action(command,metadata) 每次推进恰好一个 native step，且负责原生奖励/记录；给出真实宿主时必须保留来源和现场护栏。

## 进入条件

- case 前缀 make_kong__，同 job identity/最后 completed 指令边界匹配，单环境、step_lim=600；equivalent=true、actual_instance 及实际类别 bounds 的 SHA 与资产记录一致；目标 Zup<30°、其余手牌 Yup<7°，仅剩 final reward 阶段。
- bonus 初始位姿距归档 REFERENCE≤.005 m/3°；grasp_prior_380_415.npz 固定 SHA；合法关节代表及当前限制，剩余预算≥估计+2，180 pickup actions 上限；80 后续动作 reserve 仅诊断。

## 返回与退出条件

- 高位撤退/对角/下降进入原姿态、仅高位开手，RightPrepare 并行准备右臂；每步 q 跳变≤.20 rad、工具跟踪≤.015 m/12°、准备后右关节偏差≤.08 rad；保持手牌条件。row397 固定左 link6 相对物体参考，漂移≤.010 m/10°，实际观测提升>.010 m 才 certified。
- 创建 mahjong_bonus_pickup/ 下 state、plan、first_grasp_reference、result 等；返回 status,counts_as_success=false,native_begin/end,bonus_actions,remaining_native_budget,advisory_transfer_final_steps/advisory80_remaining,fixed_reference_created,pickup_reference_certified_by_lift,next,extra。

## 失败反馈

- same_job_case_mismatch、资产/姿态/预算不符、IK/跟踪/固定参考错误或 end 拒绝；try 内异常 result stopped_exception；目录存在等初始错误传播。

## 本次离线覆盖

- 实际35行先验+合成同 job/理想 IK/物体随动，72动作、native_end172、row397 参考，返回 bonus_pickup_lift_observed 但 counts_as_success=false；错 case 零动作拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实抓取、资产等价、双臂碰撞、原生奖励和交接。

## 优点

- 固定参考及逐步观测门槛、预算和同 job 来源限制。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 归档目录缺相邻资源，示例仅将已经发布的 robodojo-mahjong NPZ 按实际摘要映射到原文件名；缺失的 enabled_collision_bounds.json 只用显式合成 bounds，运行时需真实资产数据。
- Mock 物体随动是人为设置的假宿主反馈，不证明真实拾取。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/mahjong-bonus-pickup/0.1.0/example.py
python -B -O skills/sim/mahjong-bonus-pickup/0.1.0/example.py
```
