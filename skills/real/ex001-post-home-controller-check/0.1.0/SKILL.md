# ex001-post-home-controller-check 0.1.0

[English](SKILL.en.md)

归位反馈数值谓词

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/post_home_recovery.py) (`valid_home`) · [证据](evidence/validation.json)

## 输入与单位

- sample 对象含 angles（左右臂共 12 个关节角，rad）和 lift_m（升降高度，m）。归档 StationarySample 还含 wall_s（秒），该函数不读取它。

## 进入条件

- 调用者提供可取长度且元素为数值的 angles 和数值 lift_m。原始判断不核验时间、控制器与关节顺序。

## 返回与退出条件

- 返回 bool：恰好 12 个有限角度且各 abs(q)<0.04，abs(lift_m−0.5)<0.002。两个边界皆为严格不等式；函数不会调用 SDK。

## 失败反馈

- 值不满足时返回 False；缺失属性或非数值可抛 AttributeError/TypeError。

## 本次离线覆盖

- 12 个 0.039 rad、lift 0.501 m 通过；0.04 rad、0.503 m、11 个角、NaN 被拒绝。

## 未验证范围

- 真实归位、采样新鲜性、控制器切换及恢复流程 restore_after_homing；真机/仿真运行。

## 优点

- 精确的关节与升降门槛，独立于 SDK。

## 局限性

- 仅判断几何数值；安全切换需要归档 restore_after_homing 的额外证据。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex001-post-home-controller-check/0.1.0/example.py
python -B -O skills/real/ex001-post-home-controller-check/0.1.0/example.py
```
