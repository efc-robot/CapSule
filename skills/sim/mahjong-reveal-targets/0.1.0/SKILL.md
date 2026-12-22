# mahjong-reveal-targets 0.1.0

[English](SKILL.en.md)

从实测入口揭示匹配目标牌

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/__init__.py) (`reveal_tiles`) · [证据](evidence/validation.json)

## 输入与单位

- reveal_tiles(env,emit_action,last_command,targets)：2或3个不同语义手牌标签，last_command 原生前一动作；读取全部14牌世界 xyz(m),wxyz 及目标线/角速度（m/s,rad/s）。
- env_idx=0，世界位姿 xyz(m),wxyz，6轴关节 rad，grip 为原生归一化 [0,1]。emit_action(command,metadata) 每次推进恰好一个 native step，且负责原生奖励/记录；给出真实宿主时必须保留来源和现场护栏。

## 进入条件

- 按实测 X 从左到右；非目标始终 Yup<7°，已揭牌 Zup<30°，入口待解决目标可暂时过渡；剩余目标平均 X<0 选 left_arm，否则 right_arm，使用非目标 upright 参考模板。

## 返回与退出条件

- 先后撤上移 .05 m，最多24等待动作/25观察，连续3次目标 upright 或 faceup 且速度 norm<.02 m/s/<.20 rad/s；随后 guard 只豁免当前 active，8步 clearance 闭合归一化 grip至0；依次 topple 未揭牌，最后3次 faceup_hold。Motion 验证一动作一步、IK/限位/跟踪；返回 status='revealed',order,last_command。

## 失败反馈

- 错误 target 数或标签 ValueError；非目标倾倒、已揭干扰、入口未稳定、Motion/IK/终止异常传播；原 Motion may raise OfficialSuccess。

## 本次离线覆盖

- 两合成目标一已揭/一直立、原26点先验及理想 host；91动作、2 settle、8 close、order [mahjong0_0,mahjong0_1]；非目标倾倒零动作拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实目标识别、运动稳定、物理翻倒/碰撞与奖励。

## 优点

- 实际入口相位/稳态、限时观察、非目标护栏。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 归档目录缺相邻资源，示例仅将已经发布的 robodojo-mahjong NPZ 按实际摘要映射到原文件名；缺失的 enabled_collision_bounds.json 只用显式合成 bounds，运行时需真实资产数据。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/mahjong-reveal-targets/0.1.0/example.py
python -B -O skills/sim/mahjong-reveal-targets/0.1.0/example.py
```
