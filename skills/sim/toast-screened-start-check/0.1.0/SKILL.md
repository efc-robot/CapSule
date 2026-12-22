# toast-screened-start-check 0.1.0

[English](SKILL.en.md)

筛选轨迹起点一致性

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/toast/screened_motion_v82.py) (`validate_replay`) · [证据](evidence/validation.json)

## 输入与单位

- current、screened 为六关节角 rad；result 为规划字典 status、position（N×6 rad）。

## 进入条件

- status='Success'，current/screened shape=(6,)，轨迹 1≤N≤1400，全部有限。

## 返回与退出条件

- drift=max(abs(current−screened))，first=max(abs(trajectory[0]−current))；返回 (drift,first) rad，drift≤.001 且 first≤.05。

## 失败反馈

- RuntimeError live_screen_replay_invalid 或 live_screen_replay_start_mismatch；错误类型可能传播 NumPy 异常。

## 本次离线覆盖

- current=.001、screened=0、首点 .02，返回 .001/.019；漂移 .0011、首点 .051、Failed 拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实规划、碰撞、动态追踪及任务。

## 优点

- 明确检查筛选结果形状、有限性与起点误差。

## 局限性

- 只核对起点，不证明后续关节限制/扫掠/物理安全。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/toast-screened-start-check/0.1.0/example.py
python -B -O skills/sim/toast-screened-start-check/0.1.0/example.py
```
