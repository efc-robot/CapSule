# tower-support-contact 0.1.0

[English](SKILL.en.md)

支撑投影与高度接触判据

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/support_release.py) (`support_report`) · [证据](evidence/validation.json)

## 输入与单位

- support_report(object_pose,object_vertices,supports,required_count=1,table_height=None,gap_limits=(-.001,.003))；对象世界 xyz(m),wxyz、局部 N×3 顶点(m)；supports 元素 id,pose,vertices；table_height 为世界桌面 z(m)，gap_limits m。

## 进入条件

- 不同 support identities，调用者提供可构造 XY 凸包的有效顶点与姿态。

## 返回与退出条件

- 目标 bottom 和投影顶点均值 center；各 support gap=bottom−max(support_z)，XY 凸包 LP overlap，gap 位于闭区间才 geometric_contact；裁剪实际重叠多边形，合并凸包检查 center supported（容差1e-6）。supported=接触数≥required_count 且中心支持，或 table_gap 在界内且 required_count=1。
- 返回 supported,details（object,vertical_gap_m,projection_overlap,center_inside,geometric_contact）,projected_center_supported,table_gap_m,required_count,scope。

## 失败反馈

- 重复 id ValueError；凸包/姿态异常传播；缺足够接触/中心/高度返回 false。

## 本次离线覆盖

- 合成板 2 个离散支撑接触通过，单支持要求2失败，桌面 fallback 要求1通过，升高10mm失败；重复 id 拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实接触力、网格、动态支撑或释放后的稳定。

## 优点

- 实际重叠多边形凸包和高度门槛，双板支撑区分。

## 局限性

- 凸投影/顶点均值几何近似，非接触力或真实质量中心证据。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-support-contact/0.1.0/example.py
python -B -O skills/sim/tower-support-contact/0.1.0/example.py
```
