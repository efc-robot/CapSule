# ex00185-wrist-observation 0.1.0

[English](SKILL.en.md)

腕部光学射线与工作面相交

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/85-real-scan/wrist85.py) (`project`) · [证据](evidence/validation.json)

## 输入与单位

- cam：4×4 光学坐标到参考（原任务基座）坐标变换，平移 m；pixels：二维像素数组 N×2；K：3×3 内参，D：OpenCV 畸变系数，cf：工作面 z 对 xy 的平面系数，h：目标平面截距 m。

## 进入条件

- 有效浮点像素、标定矩阵、旋转和平面；n=[-cf[0],-cf[1],1]，目标平面 n·X=h，cf[2] 不参与入口计算。

## 返回与退出条件

- undistortPoints 后构造光学方向 [x,y,1]，旋转到参考系，t=cam[:3,3]，返回 N×3 m 数组 t+vec*(h−n·t)/(vec·n)。

## 失败反馈

- 本地提取入口对 abs(vec·n)<1e-10 抛 ValueError；OpenCV 形状/类型错误传播。

## 本次离线覆盖

- 合成 K、零畸变、单位变换和平面 h=.5，两像素得 [0,0,.5] 与 [.05,-.1,.5] m；旋转后中心平行射线拒绝。

## 未验证范围

- 真实腕部成像、手眼、桌面高度、目标几何和动作。

## 优点

- 参数化提取原 project 公式，避免归档顶层文件读取和图像写入。

## 局限性

- 仅交点，未校验全部输入有限性、旋转正交性或交点在相机前方；标定由调用者保证。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00185-wrist-observation/0.1.0/example.py
python -B -O skills/real/ex00185-wrist-observation/0.1.0/example.py
```
