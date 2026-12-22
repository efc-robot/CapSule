# tower-entry-classification 0.1.0

[English](SKILL.en.md)

历史几何接触候选分类

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/entry_state.py) (`classify_entry`) · [证据](evidence/validation.json)

## 输入与单位

- classify_entry(history,grip_commands,scene,gripper,contact_neighborhood=.0015,max_relative_translation=.005,max_relative_angle_deg=5.)。history 各帧 tools[arm] 和 objects[label]['pose'] 世界 xyz(m),wxyz；grip_commands 按臂归一化 [0,1]；scene[label]['vertices'] 物体局部凸顶点(m)，gripper.parts.link7/link8.hull_vertices 局部手几何(m)。

## 进入条件

- history 非空、每臂 grip∈[0,1]；grip≥.7 略过，其他按 link7/8 符号 ±(−.01+.054×grip)m 局部 Y 偏移。输入须为可建立凸包的几何与有效姿态。

## 返回与退出条件

- 世界凸包半空间 LP 求双指与物体 margin（m），均≥−contact_neighborhood；历史 inv(tool)@object 相对末帧最大平移/旋转≤设定门槛才候选。多对象匹配 ambiguous；2臂同对象 paired_held_candidate、1臂 single、无关联且全开 empty，其他 unresolved_closed_gripper。
- 返回 mode,arms_by_object,ambiguous,reports（arm/object/finger_margins_m/relative_translation_m/relative_angle_deg/contact_candidate/relative_motion_consistent）,physical_hold_verified=false,scope,thresholds。

## 失败反馈

- 空历史/非法 grip ValueError，LP失败或退化凸包/姿态异常传播；不唯一/不稳定结果按 mode 输出。

## 本次离线覆盖

- 合成对称凸盒及2帧，paired/single/empty 三分类；历史相对位移 .01m 产生 unresolved_closed_gripper；空 history 拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实标定、接触力、物理 lift；Runtime.adopt_entry 另需至少两真实前缀状态并匹配当前帧。

## 优点

- 同时要求双侧几何近接触及连续相对运动一致，不回填持物成功。

## 局限性

- 凸近接触并非真实力/保持证明；此函数本身只要求非空 history。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-entry-classification/0.1.0/example.py
python -B -O skills/sim/tower-entry-classification/0.1.0/example.py
```
