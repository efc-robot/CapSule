# isaac-depth-image 0.1.0

[English](SKILL.en.md)

米制深度灰度图

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/sim/isaaclab/cameras.py) (`depth_image`) · [证据](evidence/validation.json)

## 输入与单位

- depth 为 H×W 数值深度（m，原相机深度）；far 为显示远界（m，默认2）。

## 进入条件

- 调用者提供二维数组及有限正 far；函数对 far/shape 未显式校验。

## 返回与退出条件

- depth>0 时 grey=255−clip(depth/far,0,1)×200，否则0；转换 uint8 截断，重复3通道返回 H×W×3。

## 失败反馈

- 非正深度黑色，超过 far 饱和55；格式错误可能传播 NumPy 异常，不保证非法 far 或 NaN 的物理含义。

## 本次离线覆盖

- 合成 [[0,.5,1],[2,3,-1]] m 得 [[0,205,155],[55,55,0]]，三通道相同；far=1 时 .5/1 得155/55。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实深度采集、标定和距离测量准确性。

## 优点

- 本地提取纯 NumPy 显示映射无需 Isaac。

## 局限性

- 8 位显示图不可逆恢复精确深度；不检查相机坐标/遮挡。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/isaac-depth-image/0.1.0/example.py
python -B -O skills/sim/isaac-depth-image/0.1.0/example.py
```
