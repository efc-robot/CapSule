# ex00185-pen-label-error 0.1.0

[English](SKILL.en.md)

离线像素标注误差

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/85-real-pen/offline_visual_servo85.py) (`pixel_error`) · [证据](evidence/validation.json)

## 输入与单位

- x 字典：target_center_px（如有且真值）或 top_manual（非空像素点列表取平均），gripper_center_px，image_size=[w,h]（默认 640×480 px）。原图像 u/v 坐标，单位 px。

## 进入条件

- 调用者应提供同一图像中的有限数值标注，w,h 正数；原入口未明确校验所有数值。

## 返回与退出条件

- 返回 target_center_px、gripper_center_px、error_u_px=target_u−grip_u、error_v_px、error_norm_px=hypot、error_u_normalized=du/w、error_v_normalized=dv/h；不输出基座位移。

## 失败反馈

- 零宽/高或空 centroid 点导致 ZeroDivisionError；缺键/非法类型可抛 KeyError/TypeError/ValueError。NaN/Inf 未显式拒绝。

## 本次离线覆盖

- 合成目标 [330,232]、夹爪 [320,240] 得 (10,-8) px、范数 12.806248474865697、归一化 (0.015625,-0.0166667)；centroid 回退为 [10,8] 且误差为零；零宽拒绝。

## 未验证范围

- 真实标定/自动分割、深度与手眼变换、时间关联、抓放控制。

## 优点

- 直接计算像素残差与归一化误差，能复用离线人工标注。

## 局限性

- 不估计角度或物理尺度；输入检查有限，不能视作站点动作指令。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00185-pen-label-error/0.1.0/example.py
python -B -O skills/real/ex00185-pen-label-error/0.1.0/example.py
```
