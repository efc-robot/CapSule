# sim-grasp-geometric 0.1.0

[English](SKILL.en.md)

场景几何抓取与角度候选

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`grasp`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- obj 为场景物体名，part/body 可选几何部件，shape/offset 可选显式形状及相对 body 的刚体变换；世界位置和高度为 m，关节/角度参数以 rad 为主。
- grasp(ctx,obj,part=None,*,arm=None,shape=None,offset=None,body=None,point=None,approach=None,then=None,max_angle=None)：point 世界偏好抓点(m)，approach 世界方向，then 后续直线位移(m)，max_angle 为 rad 标量或列表。

## 进入条件

- 按 _target_attempts 择目标，普通整物体优先原 body frame，显式部件保留分组；rim/container 无 approach 时向 −Z，缺 angle 默认15°。原 grasp 拒绝平放未准备的薄物体，臂可达且闭合/物理保持需测。

## 返回与退出条件

- relaxed 按输入 max_angle 序列逐一尝试，Unreachable 时放宽，Unmet 优先传播；仅 no reachable grasp 允许下一目标组。原 Grasping.grasp 自身尝试候选/预抓取/闭合及保持；返回 arm,grasp,supports,finger_gap,regrasps,choice_s,tcp_object,closure_check 等。

## 失败反馈

- 无可达抓取 Unreachable/Unmet；未准备薄物体 ValueError；其他 planning/check 错误传播。

## 本次离线覆盖

- 实际 wrapper/relaxed，Stub grasp 在 .1rad 拒绝、.3rad 接受 left；再模拟全部角度拒绝传播 no reachable grasp。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实候选几何、IK、闭合/接触与场景运动。

## 优点

- 保留角度候选顺序、目标分组及失败类型。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- grasp 实际动作由 Stub 返回；未测试薄体准备及接触测量。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-grasp-geometric/0.1.0/example.py
python -B -O skills/sim/sim-grasp-geometric/0.1.0/example.py
```
