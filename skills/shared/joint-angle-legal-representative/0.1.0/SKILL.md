# joint-angle-legal-representative 0.1.0

[English](SKILL.en.md)

交集三组限位，对各旋转关节独立选择合法且最近的 2π 等价角。

入口 · `skill.py:call(raw, current, types, urdf_limits, hard_limits, soft_limits)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/legal_joint_representative.py) (`nearest_legal`) · [验证证据](evidence/validation.json)

## 输入与单位

- raw、current：一维 N 关节向量，revolute/continuous 为 rad，非旋转关节用对应的原位置单位。types：N 个相应关节类型字符串。
- urdf_limits、hard_limits、soft_limits：形状 (N,2) 的下/上限数组，关节顺序和单位一致。允许无穷边界，拒绝 NaN。

## 进入条件

- 向量形状相同、限位匹配 N×2、raw/current 有限、限位无 NaN、types 长度 N。各关节 lo 为三组下限最大值、hi 为三组上限最小值。

## 返回与退出条件

- 返回 (numpy.ndarray, info 字典)。info 含 shift_turns（整数 2π 圈数）、legal_lower、legal_upper、raw_delta=raw−current、normalized_delta=result−current。非旋转类型不移圈。

## 失败反馈

- ValueError：关节/限位形状不匹配、非法关节或限位、空合法区间、无合法等价角、无合法值。revolute/continuous 以外类型走不移圈分支。

## 本次离线覆盖

- 混合 revolute/continuous/prismatic 合成向量返回 [0.2,0.3,0.1]、移圈 [−1,+1,0]、合法下限 [−0.4,−0.6,0]、上限 [0.4,0.6,0.3]、归一化差 [.05,.05,.05]。
- 拒绝空交集、无等价角、非旋转关节越界、非有限关节和形状不符。

## 未验证范围

- 实际 Isaac 宿主的 URDF/runtime_limits 读取、实机限位、连续关节无界边界、IK/碰撞与轨迹。

## 优点

- 融合独立限位来源，报告精确移圈和位移向量。

## 局限性

- 仅逐关节归一化，不验证碰撞或轨迹可行性。调用者提供正确关节类型、单位、长度和限位。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/joint-angle-legal-representative/0.1.0/example.py
python -B -O skills/shared/joint-angle-legal-representative/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
