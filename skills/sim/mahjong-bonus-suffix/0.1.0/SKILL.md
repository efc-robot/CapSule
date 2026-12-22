# mahjong-bonus-suffix 0.1.0

[English](SKILL.en.md)

同 job 三段 bonus 编排

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/bonus_suffix.py) (`run`) · [证据](evidence/validation.json)

## 输入与单位

- run(env,emit_action,out)：out 包含 identity.json、suffix_actions.jsonl 与子阶段证据；env 提供当前 native 步数、单环境及场景/机器人。
- env_idx=0，世界位姿 xyz(m),wxyz，6轴关节 rad，grip 为原生归一化 [0,1]。emit_action(command,metadata) 每次推进恰好一个 native step，且负责原生奖励/记录；给出真实宿主时必须保留来源和现场护栏。

## 进入条件

- identity case 以 make_kong__ 开头；read_same_job_hold_grips 校验 job/out、单环境600步未终止、末尾 submitted/completed step 和 metadata 一致、4项命令 schema、有限6/1轴、grip∈[0,1]。

## 返回与退出条件

- 保存 entry target 诊断，依次 run_bonus、run_handover、run_place；pickup status=bonus_pickup_lift_observed 且 certified is True，handover status=right_only_physical_carry_observed 且 verified is True；证书同状态、reset_allowed=false、physical right_only_carry_verified=true、verified_native_step 等于当前 step，才调用放置。
- 返回 result，含 status,counts_as_success=false,native_begin,native_budget=600,pickup/handover/placement（到达的分段），成功返回序列状态 bonus80_sequence_returned、native_end、complete_case_claim=false；写 bonus80_result.json。

## 失败反馈

- 错误 case 或 continuity 异常抛出；状态拒绝 pickup_not_certified/handover_not_certified/receiver_certificate_invalid；文件/子阶段异常传播。

## 本次离线覆盖

- 实际 orchestration 与合成 job/目标、三个 stage Stub：证书步数一致时 pickup→handover→place；错误证书步数时不调用 place；两者 counts_as_success=false，零物理动作。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实三段联合闭环、原生任务成功、真实同 job 证书。

## 优点

- 明确串联证书门槛与当前边界，拒绝后不中途继续。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 归档目录缺相邻资源，示例仅将已经发布的 robodojo-mahjong NPZ 按实际摘要映射到原文件名；缺失的 enabled_collision_bounds.json 只用显式合成 bounds，运行时需真实资产数据。
- 这里 stage 回执是 Stub；每个实际子阶段的 Mock 契约另行测试。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/mahjong-bonus-suffix/0.1.0/example.py
python -B -O skills/sim/mahjong-bonus-suffix/0.1.0/example.py
```
