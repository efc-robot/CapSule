# wrist-servo-decision 0.1.0

[English](SKILL.en.md)

由已融合腕部观测返回一步双臂视觉伺服/下降决策，不执行动作。

入口 · `skill.py:call(readings, z_mm, angles, cfg)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/legacy-tower-real/tower/skills/wrist_servo.py) (`plan`) · [验证证据](evidence/validation.json)

## 输入与单位

- readings：左/右两项 Reading 形状对象，含 px（有符号中心偏移，像素）、dx_mm（融合横向估计，mm）、projected_mm 与 edges_mm（mm）、scale（px/mm）、gap_px（像素）。z_mm：两 TCP 相对桌面高度 mm；angles：两指垫倾角 rad。
- cfg：gap_min_px=6、center_px=17、edge_off_mm=4、level_rad=.024、tilt_step_rad=.034、close_below_mm=18、work_height_mm=16.4、servo_gain=.35、servo_bound_high_mm=2、servo_bound_low_mm=1、bound_switch_mm=27、descend_max_mm=3、recover_side_mm=1.5、recover_up_mm=1.5（原源码默认值）。

## 进入条件

- 调用者提供新鲜有限观测、有效高度/倾角标定及所需 cfg 键。左/右臂顺序，+dz 向上、−dz 向下。有符号 dx/tilt 遵循原腕部控制约定，不转世界系。

## 返回与退出条件

- 返回 Step 数据类 stage、dx_mm、dz_mm、tilt_rad（各两个元素）、kind（可选偏差）、note。该函数可能返回 reobserve、recover、close、servo、down。
- 最小间隙 ≤ gap_min 时，双侧小间隙或方向不明则 reobserve，否则侧移/上抬 recover。对中平整且最大高度低于闭合阈值则 close。servo 按高度和剩余投影净空限制倾角/横移；down 将下降限制至目标工作高度。

## 失败反馈

- reobserve kind=unclear 和 recover/裁剪 kind=gap_small 是决策反馈，不是异常。缺 cfg、 格式错误的观测可能引发 KeyError/索引或类型错误；入口不完整验证输入。

## 本次离线覆盖

- 合成对中低高度得到 close；[20,18] 高度得到 down [−3,−1.6] mm；左侧倾斜偏移 servo 限至 dx=1 mm、tilt [.034,−.02] rad。
- 单侧小间隙且左方向明确时 recover，dx [−1.5,0]、dz [1.5,0]；双侧小间隙时 reobserve/unclear。

## 未验证范围

- 原生腕图/边缘采集、实际 Reading 到控制器集成、闭环 recovery/run、机械臂运动学/碰撞/力及真机/仿真抓取。

## 优点

- 确定性单步决策，显式优先投影净空并逐臂裁剪偏移。

## 局限性

- 仅基于调用者观测的一次决策，不发指令、不验证标定、物理净空或结果。合成结构化观测测试所用属性。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/wrist-servo-decision/0.1.0/example.py
python -B -O skills/shared/wrist-servo-decision/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
