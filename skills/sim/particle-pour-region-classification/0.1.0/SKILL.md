# particle-pour-region-classification 0.1.0

[English](SKILL.en.md)

颗粒区域互斥分类

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/85-sim-pour/audit_desktop85.py) (`classify_particles`) · [证据](evidence/validation.json)

## 输入与单位

- particles：N×3 世界系颗粒位置（m）；bottle_pose：4×4 瓶局部到世界刚体变换。返回布尔掩码。

## 进入条件

- 有效有限坐标、正交旋转、符合该固定场景的瓶和碗几何；该入口未做显式有限性/形状校验。

## 返回与退出条件

- local=(particles−t)@R；瓶局部 z 严格 0..0.107 m，沿 z 的 radius 在 [.006,.025,.072,.092,.101] 插值 [.022,.027,.025,.020,.019] m，径向<radius+.002。
- 碗中心世界 xy=[.204,.7] m，高度=world_z−.7423，严格 .006.. .085 m；radius 在 [.008,.022,.052,.084] 插值 [.027,.040,.060,.071] m；径向<radius 且排除瓶。返回 (bottle,bowl) 两个 length-N bool ndarray。

## 失败反馈

- 超出几何区域为 False；不合形状可能触发 NumPy shape/index 错误，非有限输入不显式报错。

## 本次离线覆盖

- 合成 5 点：瓶/碗重合点归瓶，第二点归碗，其余外部/基底/过高皆 false，空 (0,3) 返回两个空掩码。

## 未验证范围

- 真实 PhysX 粒子、不同资产与姿态、动态接触、液体奖励和任务成功。

## 优点

- 在固定几何定义下互斥分类，避免双计数。

## 局限性

- 经验包络为该归档场景特有，非通用容器模型；不验证轨迹或原物理状态。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/sim/particle-pour-region-classification/0.1.0/example.py
python -B -O skills/sim/particle-pour-region-classification/0.1.0/example.py
```
