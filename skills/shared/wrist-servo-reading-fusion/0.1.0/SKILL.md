# wrist-servo-reading-fusion 0.1.0

[English](SKILL.en.md)

融合腕部边缘与投影偏移，保留分歧供后续决策。

入口 · `skill.py:call(side, edges_mm, projected_mm, scale, cue, cfg)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/legacy-tower-real/tower/skills/wrist_servo.py) (`measure`) · [验证证据](evidence/validation.json)

## 输入与单位

- side：left/right。edges_mm：非空有符号度量边缘偏移序列（mm）。projected_mm：投影偏移（mm）或 None。scale：板顶每 mm 像素数。
- cue：含 center_px（侧别转换前的有符号中心提示量，像素）、gap_px（像素）、可选 angle（度，默认0）的字典，或 None。cfg：edge_spread_mm、disagree_mm（均为 mm，默认6和3）。

## 进入条件

- 调用者提供正确侧别、有限边缘估计、比例及符合腕部约定的标定 cue。函数仅显式检查 cue/edges/projected 是否存在及 projected 是否有限。

## 返回与退出条件

- 返回 (Reading, None) 或 (None, "unclear")。Reading 字段 side、px（右为 center_px，左取负）、dx_mm、metric_mm=边缘均值、projected_mm、scale、gap_px、angle_deg、edges_mm 元组、disagree。
- 边缘极差 ≥ edge_spread_mm 或 |projected−metric| ≥ disagree_mm 则分歧。分歧取绝对值较小者（相等优先 metric）；否则平均 metric 与 projected。

## 失败反馈

- cue/edges 缺失/空、projection 缺失/非有限返回 (None,"unclear")。缺 cue/cfg 键或错误类型可能抛异常。分歧仍返回有效保守观测。

## 本次离线覆盖

- 左侧边缘 [2,4]、投影4、中心提示10 得 metric 3、dx 3.5 mm、px −10、无分歧。右侧边缘 [1,9]、投影2 得分歧并取保守 dx 2 mm。
- 空边缘、NaN 投影、缺 cue 返回 unclear。

## 未验证范围

- 实际图像提取、光学度量标定、比例有限/正值验证、物理间隙/接触及下游真机/仿真动作结果。

## 优点

- 保守融合与显式分歧标志，保留输入估计及侧别符号约定。

## 局限性

- 仅所选观测融合。无效侧别走非 right 符号分支；不全面验证边缘、cue 数值和比例。不驱动执行器或做坐标变换。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/wrist-servo-reading-fusion/0.1.0/example.py
python -B -O skills/shared/wrist-servo-reading-fusion/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
