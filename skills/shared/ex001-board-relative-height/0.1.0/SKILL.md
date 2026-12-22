# ex001-board-relative-height 0.1.0

[English](SKILL.en.md)

在已观测的静止腕部参考区间内插值板面相对高度。该计算仅用于验证。

入口 · `skill.py:call(ref, side, signature, measurements, drift_mm, rotation_deg, opening_change_rad)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/65-real/boardheight.py) (`relative_height`) · [验证证据](evidence/validation.json)

## 输入与单位

- ref：包含 side、signature、lo、hi、scale 的字典。lo/hi 为光学高度（mm），scale 为 motion_reference 中实测 TCP 位移（mm）除以 hi−lo。
- side：left 或 right；signature：与参考一致的标识；measurements：至少三份同一静止位姿的字典，包含 kind=long、height_mm、threshold_span_mm、p90（图像残差，像素）、angle_deg 和 tests（阈值支持次数）。
- drift_mm（mm）、rotation_deg（度）、opening_change_rad（rad）为相对参考投影几何变化。

## 进入条件

- 调用者提供符合 motion_reference 的参考区间：150 < lo < hi < 340 mm、35 ≤ hi−lo ≤ 80 mm、0.80 < scale < 1.2；侧别及标识一致。relative_height 不会重新核验参考区间构建。
- 0 ≤ drift_mm < 4、0 ≤ rotation_deg < 2、0 ≤ opening_change_rad < 0.015；长板观测 threshold_span_mm 在 0–12、p90 在 0–4、angle_deg 在 0–10、tests ≥ 2；高度有限、极差 ≤ 7 mm、中位数位于闭区间。

## 返回与退出条件

- 返回字典 change_mm=(中位数−lo)*scale、observed_range_mm=最大−最小、absolute_height_mm=None、motion_authorized=False。高度遵循参考光学/TCP 相对位移约定，不是基座系绝对高度。

## 失败反馈

- ValueError：侧别/标识不一致、投影几何变化、图像数不足、轮廓不可靠、观测不稳定、禁止外推。缺失键可能抛出 KeyError。

## 本次离线覆盖

- 合成参考 200–250 mm、scale 1.1、高度 219/220/221，得到相对位移 22 mm、极差 2 mm；下边界返回零位移。
- 拒绝错误侧别、漂移 4 mm、两张观测、p90=4.1、极差 20 mm、中位数 251 mm 外推。

## 未验证范围

- 真实图像轮廓/PnP、参考标定和实际 TCP 精度、绝对高度、夹持净空、真机/仿真动作及任务成功。

## 优点

- 显式参考身份、几何与可靠性门槛；始终不授权运动。

## 局限性

- 仅适用于同一静止位姿的长板观测；不能外推或推断夹持净空。归档模块载入 OpenCV/SciPy，选定函数计算本身使用 NumPy。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/ex001-board-relative-height/0.1.0/example.py
python -B -O skills/shared/ex001-board-relative-height/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
