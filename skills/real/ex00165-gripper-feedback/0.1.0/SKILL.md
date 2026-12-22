# ex00165-gripper-feedback 0.1.0

[English](SKILL.en.md)

双臂负载保持反馈循环

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/paired_feedback_lean.py) (`run`) · [证据](evidence/validation.json)

## 输入与单位

- req['path'] 为 N×2×6 转动关节角（rad），N=2..15，左右臂顺序；req['chains'] 两个共同参考系 FK 描述：base 4×4、fixed 6×4×4、axes 6×3、tcp 3 向量（位置 m）；speed_mps（m/s），grip=[min,max]（rad）。
- current() 返回 actual (2×6)、grips（两侧）、第三个未使用字段；send(command) 接收 2×6 rad 指令；stamp(event,**fields) 记录；require(ok,reason) 必须在 false 时抛异常。

## 进入条件

- 有限路径满足每轴下限 [-2.7925,0,-2.7925,-1.5708,-1.5708,-1.9199] 和上限 [2.7925,3.6652,0,1.5708,1.5708,1.9199] 内 0.001 rad 余量；0.012≤speed≤0.10；0.30<grip_min<grip_max<0.68；起点最大偏差<0.035 rad。
- 标称两手相对位移变化<5 mm；每段平均 TCP 位移 0.001<length<0.32 m；真实使用须由调用者独立检查场景、碰撞、控制器及会话。

## 返回与退出条件

- 每轮验证夹持区间、相对误差<12 mm、姿态漂移<0.057 rad、关节跟踪<0.075 rad；相位根据进度与误差限制，经阻尼 Jacobian 修正；指令必须在关节硬界内。完成时 u≥0.9999、位移误差<5.5 mm、相对误差<5 mm。
- 返回 None；paired_sample 记录 segment,u,tcp,relative_error,grip；paired_endpoint 记录 segment,q,target,relative_error,tcp,grip。TCP/误差为 m。

- 每段 duration=max(.42,1.85×length/speed,1.85×最大关节变化/.30)（秒），deadline 为 2.5×duration+1.75 s；相对误差≥8 mm 时保持相位，进度上限为 (max(progress,0)+.009)/length。阻尼 .006，单轴修正剪裁至 ±.022 rad，名义循环间隔 .036 s；不满足条件时由 require 拒绝。

## 失败反馈

- require 拒绝则停止循环；跟踪超时且误差仍小（相对<6 mm、关节<0.032 rad）抛 PairedPacePause，否则 RuntimeError。回调异常传播。

## 本次离线覆盖

- 理想合成 FK、虚拟时钟和回读：两臂从 [0,.5,-.5,0,0,0] 到首轴 .02 rad，13 次命令、相对误差 [0,0,0]；grip=.3 时 hold changed，零命令。

## 未验证范围

- 真实 FK/控制时序、超时和滑移、负载、碰撞、夹具及物理输运；真机/仿真。

## 优点

- 显式反馈和持续夹持、相对位姿与关节限幅检查。

## 局限性

- 需要提供真实 current/send/stamp/require 适配；示例为理想跟随，不验证物理保持。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-gripper-feedback/0.1.0/example.py
python -B -O skills/real/ex00165-gripper-feedback/0.1.0/example.py
```
