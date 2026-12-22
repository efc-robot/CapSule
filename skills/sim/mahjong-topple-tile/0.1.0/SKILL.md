# mahjong-topple-tile 0.1.0

[English](SKILL.en.md)

单张直立牌翻倒

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/mahjong_cap/__init__.py) (`topple_tile`) · [证据](evidence/validation.json)

## 输入与单位

- topple_tile(motion,label)：motion 含 env、tool() 返回世界 link6 xyz(m),wxyz、move(goal,stage,spacing,deg)；label 由 layout 解析；调用者已准备闭合手及 guard。

## 进入条件

- read_pose 有限，初始 Yup<7°；style.template 使用 validated_push_style.npz 的 source_object_pose/link6_world，把原姿态相对目标变换，水平 forward 单位化，pre 后退 .012 m/上 .008 m。

## 返回与退出条件

- high=pre、z=max(tool_z,pre_z+.04)，move high(.012m,6°),lower(.008m),precontact,全部模板 waypoint；若 measured 7<Yup<80° 且30≤Zup<85°，最多10次沿 forward 每次 .002 m 延伸（step .0021 m、3°），Zup<30°提早停；最后后退 .05 m并上 .05 m，Zup<30°才返回 None。

## 失败反馈

- 非直立 ValueError expected upright tile；退后未 faceup RuntimeError；Motion/资源异常传播，可记录 CAP_REVEAL_ARM_AUDIT 路径下扩展日志。

## 本次离线覆盖

- 真实26点模板与 Mock motion，30 moves（26 contact），Mock 目标翻面后通过，重复调用因非 upright 拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实物体接触、部分翻倒扩展、夹爪及碰撞。

## 优点

- 保留原模板、有限延伸及最终观测门槛。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 归档目录缺相邻资源，示例仅将已经发布的 robodojo-mahjong NPZ 按实际摘要映射到原文件名；缺失的 enabled_collision_bounds.json 只用显式合成 bounds，运行时需真实资产数据。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/mahjong-topple-tile/0.1.0/example.py
python -B -O skills/sim/mahjong-topple-tile/0.1.0/example.py
```
