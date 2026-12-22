# tower-evidence-packet-check 0.1.0

[English](SKILL.en.md)

在交接处校验图像、深度、编码器和单调包证据。本抽离原语显式传入已标定关节限位。

入口 · `skill.py:call(packet, previous=None, *, joint_limits)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/65-real/evidence.py) (`validate_packet`) · [验证证据](evidence/validation.json)

## 输入与单位

- packet：head/left/right uint8 H×W×3 图像（原始 RGB），depth uint16 形状 (360,640)，单位 mm；q 有限形状 (2,6)，rad；grip 有限形状 (2,)，角度开度读数 rad，按左右臂顺序。
- 若提供 previous，两个字典均需 seq（序号）、stamp 和 published（原 session 的仿真秒数和发布经过秒数；实现仅比较 float 顺序）。
- joint_limits：有限 (2,6) 下/上限行，单位 rad，各关节下限严格小于上限。

## 进入条件

- 每个帧三通道且 frame[::8,::8].std() ≥3；深度至少 5000 非零像素；q 在 lower−.01 与 upper+.01 rad 闭区间内。存在 previous 时 seq/stamp/published 均须严格递增。

## 返回与退出条件

- 接受时返回 None。抽离实现注入限位而不导入原机器人标定。无运动、图像/坐标变换或标定采集，不修改数据包。

## 失败反馈

- 标定限位不合法抛 ValueError；相机无效、头部深度不足、编码器无效、关节超标定、陈旧包抛 Hold(RuntimeError)。缺键/错误对象类型可能传播异常。

## 本次离线覆盖

- 合成 RGB 方差、恰 5000 深度非零像素、关节处于上限+.01 rad 边界、有限 grip 和递增计数通过。
- 拒绝恒定右相机、4999 深度像素、NaN 编码器、上限1时q=1.011、分别陈旧的三个顺序字段、相等上下限。

## 未验证范围

- 真实相机/深度内容/标定、同步或壁钟新鲜度、夹爪开度/力、真机/仿真采集及协调运动。

## 优点

- 针对声明的形状/顺序和标定限位提供离线拒绝门槛。抽离实现无宿主依赖。

## 局限性

- 不检查精确图像分辨率、深度大小、夹爪开度限位、跨帧同步或绝对时间。合成通过不代表执行许可。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/tower-evidence-packet-check/0.1.0/example.py
python -B -O skills/shared/tower-evidence-packet-check/0.1.0/example.py
```

本入口是已抽离的纯计算代码，归档中的其他宿主依赖不会导入。公开源摘要由结构校验核对。
