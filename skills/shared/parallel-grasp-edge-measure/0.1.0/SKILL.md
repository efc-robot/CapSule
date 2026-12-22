# parallel-grasp-edge-measure 0.1.0

[English](SKILL.en.md)

在调用者提供的以抓取工具中心为原点的整流俯视图中估计对向近似平行边。

入口 · `skill.py:call(image_bgr, mm_per_pixel, jaw_span_mm)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/65-real/parallel_grasp.py) (`measure_edges`) · [验证证据](evidence/validation.json)

## 输入与单位

- image_bgr：OpenCV 可处理三通道 BGR 整流俯视图（示例 uint8 H×W×3），图像中心为投影工具中心；图像 +x 沿夹爪轴，+y 沿图像行。
- mm_per_pixel：正有限度量比例（mm/px）；jaw_span_mm：正有限夹爪跨度（mm）。

## 进入条件

- 度量整流及中心对齐需已正确。候选线段接近图像竖直、投影长度 ≥ 夹爪跨度 20%。对向边跨越原点、宽度 ≤ 夹爪跨度、方向差 ≤6°、重叠 ≥ max(半宽,夹爪跨度20%) 且靠近中心。

## 返回与退出条件

- 返回冻结 ParallelEdges 数据类或 None。字段 across_mm（法向中点偏移）、yaw_deg（负的平均 atan(dx/dy)）、width_mm（法向间距）、shared_mm（沿边重叠长度）、midpoint_mm（相对工具中心 x,y）、normal（整流图像平面单位二维法向）。

## 失败反馈

- 比例/跨度非正或非有限时 ValueError。无合格候选或存在歧义时 None；图像格式错误可能导致 OpenCV 异常。

## 本次离线覆盖

- 合成 200×240 BGR 图，中心矩形 80×140 px，比例 .5 mm/px、跨度 60 mm：宽约 40 mm、重叠约 70 mm、中心偏移与偏航近零；空白和跨度 30 mm 返回 None，拒绝零比例。

## 未验证范围

- 真实物体图、遮挡、反光、杂乱背景、示例之外旋转/歧义边组合、度量标定、闭环抓取及真机/仿真负载成功。

## 优点

- 结合亮度和色度线段、不预设物体宽、对高评分歧义候选拒绝。

## 局限性

- 仅可见截面的局部几何，不估深度、不转世界系、不执行动作。图像和比例质量由调用者负责。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/parallel-grasp-edge-measure/0.1.0/example.py
python -B -O skills/shared/parallel-grasp-edge-measure/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
