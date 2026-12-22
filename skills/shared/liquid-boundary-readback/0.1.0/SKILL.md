# liquid-boundary-readback 0.1.0

[English](SKILL.en.md)

验证一处唯一的刚体/流体记录边界及有限粒子数据。选定入口是 validate_boundary，而非 compare_readback。

入口 · `skill.py:call(data, step)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/85-sim-pour/liquid_state_audit.py) (`validate_boundary`) · [验证证据](evidence/validation.json)

## 输入与单位

- data：包含 step_idx 和 fluid_step_idx（一维步标识）、fluid_names（非空且唯一的序列或零维 NumPy JSON 值）、按流体名称顺序编号的 fluid_i_particles 数组。
- 各粒子数组为 (流体步数, 正粒子数,3)，坐标遵循调用者记录，不做单位或坐标转换。fluid_i_velocities 和 task_reward_history 可选，仅检查键存在。step：可转换为整数的精确步标识。

## 进入条件

- 两个步数组中 step 均精确且唯一匹配、流体标识唯一、粒子轴非空、选定流体行坐标有限。

## 返回与退出条件

- 返回字典 step、rigid_row、fluid_row（从 0 开始的行号）、fluid_names、fluid_velocity_recorded、reward_history_recorded、full_original_state_proven=False。可选标志仅表示记录存在，并未验证值。

## 失败反馈

- ValueError：步数组维度错误、无匹配/多匹配、流体标识缺失/重复、粒子形状无效、选定边界非有限。缺失键可能抛出 KeyError。

## 本次离线覆盖

- 合成 step 20 解析刚体行 1、流体行 1，一个流体和两个粒子；可选标志分别不存在及存在。拒绝重复刚体步、缺少流体步、空名称、零粒子和选定边界 NaN。

## 未验证范围

- 原仿真状态、实际刚体/关节值及所有粒子步、compare_readback、速度/奖励内容、求解器/接触连续性和原生任务成功。

## 优点

- 精确步匹配与结构/有限值检查，无状态修改。

## 局限性

- 仅检查一个流体边界。刚体行只定位、不检查具体刚体字段，可选记录不检查内容，不能证明原物理状态等价。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/liquid-boundary-readback/0.1.0/example.py
python -B -O skills/shared/liquid-boundary-readback/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
