# sim-pick-with-lift 0.1.0

[English](SKILL.en.md)

抓取并验证提升的拾取入口

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`pick`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- obj 为场景物体名，part/body 可选几何部件，shape/offset 可选显式形状及相对 body 的刚体变换；世界位置和高度为 m，关节/角度参数以 rad 为主。
- pick(ctx,obj,part=None,*,arm=None,shape=None,offset=None,body=None,point=None,approach=None,height=.10,max_angle=None,need=None,base=True)；height m、angle rad；need 后续 InHand 约束；base 是否允许移动底座。

## 进入条件

- 真实普通 target 调 grasp(...,then=(0,0,height),closure_only_record=True)，plate 可先已有窄抓再 edge preparation，其他薄体不允许 point/approach/max_angle 覆盖；upright need 优先 whole-body，特定 gravity_release/hanging 失败可重新尝试。height>0 是 lift_grasp 门槛。

## 返回与退出条件

- 取 held target，按需要 prepare_thin_lift；原 lift_grasp 先 min(.02,height)m probe 后剩余提升，逐段 hold .2s，实际 rise≥min(.05,requested/2)m 且两 pad 接触、held-point slip≤.010m；失败清理/释放。返回 grasp result 加 rise、lift_check、finger_gap、tcp_object 等。

## 失败反馈

- 不兼容薄体覆盖或非正高度 ValueError；无可达/need 不满足、未 lift 或失持由宿主失败。

## 本次离线覆盖

- 实际 Grasping.pick 搭配 Stub grasp/lift_grasp，height=.06、base=false 返回合成 rise=.06；thin route 有 point 时真实拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实 probe 提升、pad 接触/失持、thin preparation、轨迹。

## 优点

- 公开入口区分薄体路线和必须提升的持物证明。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- 本例 lift_grasp 为 Stub，不证明上述升高/接触门槛。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-pick-with-lift/0.1.0/example.py
python -B -O skills/sim/sim-pick-with-lift/0.1.0/example.py
```
