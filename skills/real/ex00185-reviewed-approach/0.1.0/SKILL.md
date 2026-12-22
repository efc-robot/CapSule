# ex00185-reviewed-approach 0.1.0

[English](SKILL.en.md)

完整候选路径审核与执行回调

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/85-real-scan/whole85.py) (`run_approach`) · [证据](evidence/validation.json)

## 输入与单位

- start：左臂6轴 rad，targets：后续6轴 rad 节点列表，right：保持不动右臂6轴 rad；review(rows,period)、execute_checked(rows,period) 为调用者回调。

## 进入条件

- 路径有限且 shape=(len(targets)+1,6)，各轴严格在 [-.02,0,-2.1,-.02,-.15,-.02] 与 [.3,2.2,0,1.1,.05,.25] 之间；相邻节点最大变化≤.24 rad；旧插值器要求 2..20 节点。
- 归档 _execute_segment 采用五次平滑插值，speed=.15 rad/s、period=.025 s；右臂每采样保持固定，左臂相邻≤.00375001 rad。

## 返回与退出条件

- 一次完整路径 review(rows,period) 必须返回严格 True；然后一次 execute_checked(rows,period)，返回其结果（rows 为 M×6 rad，period 秒）。

## 失败反馈

- ValueError bad shape/outside approach/unexpected node spacing/step or arm mismatch/path rejected，或原插值器/回调异常；审核拒绝则不执行。

## 本次离线覆盖

- 两合成节点生成 31 行，period .025 s，最大步长 .0037389037 rad，终点一致；review false 和 .4 rad 节点变化拒绝，执行回调仅一次。

## 未验证范围

- 真实全路径碰撞、现场右臂状态、控制器及 SDK 执行。

## 优点

- 原归档路径与插值器均校验摘要；整路径先审核，回调执行分离。

## 局限性

- 适配器将归档历史缺失目录解析到同仓库 sdk65_lean.py，使用原 _execute_segment；回调审核与执行需宿主证明，示例只 Mock。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00185-reviewed-approach/0.1.0/example.py
python -B -O skills/real/ex00185-reviewed-approach/0.1.0/example.py
```
