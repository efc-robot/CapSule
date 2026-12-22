# bowls-wall-aligned-frame 0.1.0

[English](SKILL.en.md)

相对壁法向构造抓取旋转

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/rim_frames.py) (`wall_aligned_rotation`) · [证据](evidence/validation.json)

## 输入与单位

- outer_normal、inner_normal、outward_radial：局部物体系 finite 3-vector；object_rotation 为局部到世界 3×3 旋转。向量无量纲。

## 进入条件

- 单位化范数≥1e-10，outer·inner<0；closing=unit(outer−inner) 并按 radial 调符号；down=[0,0,-1] 投影到 closing 正交面须非退化；object_rotation 正交且 det>0。

## 返回与退出条件

- tangent 为投影单位向量，第三轴 unit(cross(tangent,closing))；返回 object_rotation@column_stack(tangent,closing,cross) 世界 3×3 旋转。

## 失败反馈

- ValueError：非法/退化法向、非相对壁、无效物体旋转。

## 本次离线覆盖

- ±X 法向、+X radial、物体绕 Z 90°：列向量 −Z,+Y,+X，行列式1；同向壁与竖直 closing 拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实壁法向提取、夹持/接触与可达性。

## 优点

- 完全由所给壁几何推导。

## 局限性

- 局部 down 是物体系 −Z；不估计位置、力或夹具开度。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/bowls-wall-aligned-frame/0.1.0/example.py
python -B -O skills/sim/bowls-wall-aligned-frame/0.1.0/example.py
```
