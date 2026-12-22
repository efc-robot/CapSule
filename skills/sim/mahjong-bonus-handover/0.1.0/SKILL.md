# mahjong-bonus-handover 0.1.0

[English](SKILL.en.md)

固定参考的 bonus 双臂交接

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/bonus_handover.py) (`run_handover`) · [证据](evidence/validation.json)

## 输入与单位

- run_handover(env,emit_action,out,pickup_subdir='mahjong_bonus_pickup')；输入同 job 拾取 result.json、first_grasp_reference.json（original_row=397、reset_allowed=false、object_in_left_link6 4×4）。先验 handover_prior_415_490.npz。
- env_idx=0，世界位姿 xyz(m),wxyz，6轴关节 rad，grip 为原生归一化 [0,1]。emit_action(command,metadata) 每次推进恰好一个 native step，且负责原生奖励/记录；给出真实宿主时必须保留来源和现场护栏。

## 进入条件

- 单环境、600 步、原 pickup 名称及 certified lift 状态、有限4×4左参考、先验摘要匹配；手牌目标 Zup<30°/其他 Yup<7°；当前左参考误差≤10 mm/10°、左 entry≤15 mm/5°、右 entry≤5 mm/3°，bonus 与 pickup endpoint 距≤5 mm，至少75剩余动作。

## 返回与退出条件

- 原75行双工具先验，合法 IK 单步≤.20 rad；失败最多6级二分；最多100动作，跟踪≤15 mm/12°及固定参考≤10 mm/10°。row466 右手归一化 grip≤.65、工具物体距离严格 .10.. .21 m 固定右参考；row468 右误差≤5 mm/5°、左仍稳定、right grip<.65，row469 前才允许左开。
- row489 要求 left grip>.85/right<.65、右参考误差≤10 mm/10°、右工具/物体/左相对位移各>10 mm、物体 z>.835 m；通过则写 receiver_reference_certified.json 与 physical_transfer_verification.json。返回 status,counts_as_success=false,native_begin/end,actions,remaining_native_budget,last_original_row,left_reference_reset=false,right_reference_row,right_dual_close_stable,right_only_physical_carry_verified,next,extra。

## 失败反馈

- 缺拾取引用、来源/起点/预算不符、IK 细分耗尽、护栏失败、右手未稳定时拒绝；异常 stopped_exception。

## 本次离线覆盖

- 真实75行先验与合成工具/对象反馈，75动作，row466 参考及489证据，返回 right_only_physical_carry_observed、counts_as_success=false；缺 pickup provenance 零动作拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实持有/双手接触、右手单独承载、实际传递和原生任务。

## 优点

- 接收参考不可重采，先验证双抱稳定再释放，单右持有验证独立。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 归档目录缺相邻资源，示例仅将已经发布的 robodojo-mahjong NPZ 按实际摘要映射到原文件名；缺失的 enabled_collision_bounds.json 只用显式合成 bounds，运行时需真实资产数据。
- 合成参考与物体随动轨迹仅用于覆盖源码门槛。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/mahjong-bonus-handover/0.1.0/example.py
python -B -O skills/sim/mahjong-bonus-handover/0.1.0/example.py
```
