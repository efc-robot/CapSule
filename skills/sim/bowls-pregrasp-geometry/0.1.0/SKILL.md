# bowls-pregrasp-geometry 0.1.0

[English](SKILL.en.md)

三碗场景保守预抓取几何

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/approach_geometry.py) (`derive_pregrasp`) · [证据](evidence/validation.json)

## 输入与单位

- grasp 为世界系腕部 link6 的 4×4 刚体位姿；object_poses 必含 bowl0/1/2 的世界刚体位姿；object_local_bbox 为同类资产本地 min/max（2×3 m）。table 为原 official_layout['Table'] 的 default_ori（wxyz）、default_pos（m）、scale（全尺寸 m）；hand_geometry 含 q_range_m=[0,.044]、links 三个 link6/7/8 的 local_bbox_m、origin_in_link6_m、q_axis_in_link6、installation_rotation_rpy_in_link6。

## 进入条件

- 位姿有限、齐次末行 [0,0,0,1]、旋转正交且 det>0；bbox 各轴 max>min；平桌四元数 [1,0,0,0]、正尺寸；安装旋转必须为 [0,0,0]，方向 −grasp x 轴要求 z>0。

## 返回与退出条件

- 构造三碗与桌的世界 AABB，各膨胀 .020 m；对每个手链接在 q=0,.044 的端点合并包围盒，沿方向求闭区间重叠最后上界 tail；distance=tail+1e-9 m，旋转不变；每个 link/障碍端点至少一轴正间隙。
- 返回 (approach 4×4,audit dict)，字段 distance_m、inflated_zero_margin_tail_m、obstacle_margin_m、numerical_epsilon_m、direction_world、q_range_m、source_link_envelopes、inflated_obstacle_bboxes_m、endpoint_separations、method、geometry_scope、margin_provenance、physical_safety_proven=false、native_full_chain_still_required=true。

## 失败反馈

- GeometryError(ValueError) 表示 setup/数据错误；CandidateGeometryError 表示候选上退方向非法、无界重叠、数值无法分离；缺键可传播。

## 本次离线覆盖

- 合成 3 碗、3 手盒与桌，distance .060000001 m、z=.260000001 m、12 个端点分离；单链接沿 q 轴增加 .044 m 行程使撤退距离为 .104000001 m；非上退和缺碗拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实手部缓存、资产网格、完整机器人运动链及扫掠/接触。

## 优点

- 解析闭区间而非离散距离网格，明确非物理安全证据。

## 局限性

- 20 mm 是实验假设，1e-9 仅数值切线解除；入口直接接收 hand_geometry，不执行 load_hand_geometry 的来源摘要检查。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/bowls-pregrasp-geometry/0.1.0/example.py
python -B -O skills/sim/bowls-pregrasp-geometry/0.1.0/example.py
```
