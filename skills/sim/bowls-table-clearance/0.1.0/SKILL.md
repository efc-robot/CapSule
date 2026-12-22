# bowls-table-clearance 0.1.0

[English](SKILL.en.md)

源碰撞顶点到桌面有符号间隙

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/table_lift_evidence.py) (`signed_clearance`) · [证据](evidence/validation.json)

## 输入与单位

- vertices 为刚体局部 N×3 顶点（m，实例比例已烘焙一次）；object_pose_env 为环境相对 4×4 位姿；env_origin 为世界平移3向量（m）；tabletop_world 为世界桌面 z（m）。

## 进入条件

- T 形状4×4、origin 长3且有限，顶点应非空有限、变换正确。源码只显式校验 T/origin，并未核验全部顶点或刚体正交性。

## 返回与退出条件

- T 平移加 origin，world=vertices@R.T+t。取最小 z 的第一个索引，返回 source_min_world_z_m、actual_tabletop_world_z_m、signed_source_clearance_m=min_z−tabletop、support_cached_vertex_index、support_world_point_m、source_pose_world、source_pose_input_frame、env_origin_world_translation、source_scale_already_baked=true、not_cooked_or_skin_clearance=true。

## 失败反馈

- 非法 T/origin 抛 ValueError invalid_live_pose_frame；空/形状错误顶点可能导致 NumPy 异常。负间隙是诊断数值。

## 本次离线覆盖

- 非零 origin 下最低点 [1,2.2,.78] m；桌 z=.77/.79 分别 +.01/−.01 m，长度2 origin 拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实 USD 顶点烘焙、cooked 形状、接触报告及支持解除。

## 优点

- 区分环境相对坐标与世界桌面高度，保留最小点证据。

## 局限性

- 仅源几何间隙；不推断物理支撑、皮肤厚度或负载。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/bowls-table-clearance/0.1.0/example.py
python -B -O skills/sim/bowls-table-clearance/0.1.0/example.py
```
