# tower-release-stability 0.1.0

[English](SKILL.en.md)

释放后样本稳定性判据

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/support_release.py) (`stability_report`) · [证据](evidence/validation.json)

## 输入与单位

- stability_report(samples,position_limit=.002,angle_limit_deg=2.)；samples 是世界 xyz(m),wxyz 位姿序列，两个上限 m/度。

## 进入条件

- 至少3个样本用于稳定性，调用者保证有效有限数组及四元数；不核查样本真实时间。

## 返回与退出条件

- 首帧为基准，所有平移范数最大 dp、所有旋转相对首帧角度最大 dq，返回 stable=(dp≤limit且dq≤limit),position_change_m,angle_change_deg,scope。

## 失败反馈

- 不足3样本返回 stable=false,reason；超限 stable=false；非法四元数/shape 异常传播。

## 本次离线覆盖

- 3帧偏差上界 .002m 通过，.003m 拒绝，2帧不足 false。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 实际释放后的时序、接触、支撑及长期稳定。

## 优点

- 显式位置与旋转门槛，拒绝不足证据。

## 局限性

- 仅有限样本首帧变化，不证明支撑力、速度或完整任务成功。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-release-stability/0.1.0/example.py
python -B -O skills/sim/tower-release-stability/0.1.0/example.py
```
