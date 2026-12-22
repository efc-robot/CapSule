# mahjong-place-tile 0.1.0

[English](SKILL.en.md)

固定接收参考的最右槽位放置

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/place.py) (`run_place`) · [证据](evidence/validation.json)

## 输入与单位

- run_place(env,emit_action,out,receiver_reference,expected_job_id)；receiver_reference 字典/JSON 路径：schema=immutable_receiver_reference_v1、arm_tag=right_arm、object_label=mahjong9_0、evidence_id 非空、object_in_link6 4×4/flat16。out 同 job 原指令边界。
- env_idx=0，世界位姿 xyz(m),wxyz，6轴关节 rad，grip 为原生归一化 [0,1]。emit_action(command,metadata) 每次推进恰好一个 native step，且负责原生奖励/记录；给出真实宿主时必须保留来源和现场护栏。

## 进入条件

- 参考末行齐次且旋转正交 atol1e-5、det≥.999；单环境、600步、未终止、目标/其他牌 Zup<30°/Yup<7°，final reward 消费前置已完成；当前固定参考误差≤.010 m/10°；runtime_target 新测、直立 peer、槽位 AABB 余量 .0015 m、同 job 夹持指令。

## 返回与退出条件

- 优先 combined transit 到目标上方20 mm，再 .003 m 间距下降；否则有限 high transit（至少 goal+80 mm 或盒顶+角半径+2 mm），平移/SLERP 连续 AABB 包络及 8 子弧重查，余量 .001 m，仅 held tile 与其他牌盒。预先预算≤剩余，最多100动作，IK合法变化≤.20 rad、工具≤.015 m/12°，左持位≤.08 rad、目标漂移≤.002 m、参考≤.010 m/10°。
- 渐开双手步数 max(1,ceil(max(1−rg,1−lg)/.15))，再1步观察。支持诊断 bottom 差<.003 m、Yup<7°、XY误差<.015 m，非开手门槛。返回 status,counts_as_success,native_begin/end,place_actions,remaining_budget,released,native_terminal_success,extra。只有宿主 end 且 success 才官方成功，写 mahjong_rightmost_place/ 日志。

## 失败反馈

- 无效参考/场景/槽位/预算、扫掠重查、IK/跟踪/滑移等以 status 拒绝；try 中异常 place_exception。

## 本次离线覆盖

- 合成 bbox、同 job、理想 IK/物体随动，19 actions，supported_release_observed、released=true、native_terminal_success=false；无效证书零动作拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实接触/支持、力、碰撞、原生奖励与终止。

## 优点

- 使用固定参考、实测最右目标及连续几何重查，原生成功独立。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 归档目录缺相邻资源，示例仅将已经发布的 robodojo-mahjong NPZ 按实际摘要映射到原文件名；缺失的 enabled_collision_bounds.json 只用显式合成 bounds，运行时需真实资产数据。
- 物体 bbox 扫掠不是夹具/全机器人碰撞；支持观察不是力证据。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/mahjong-place-tile/0.1.0/example.py
python -B -O skills/sim/mahjong-place-tile/0.1.0/example.py
```
