# sim-braced-drawer 0.1.0

[English](SKILL.en.md)

双手支撑开合滑动抽屉

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`braced_drawer`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- braced_drawer(ctx,obj,name,amount=None)：obj、滑动 joint name，amount 为绝对 opening(m)，None 表示关闭；公开入口调用 semantic._open/_close(...,brace=True)。

## 进入条件

- 原 drawer_joints.slider 解析 joint；两手均空（held 空、arms≥2）。真实 brace 在外壳实体支撑，保持 housing 平移≤5mm、旋转≤2°、其他滑块距下限≤5mm，不能移动底座。

## 返回与退出条件

- 打开选最近 active arm，在支撑上下文 grasp handle，then=direction×剩余开度、max_angle=20°、base=False；最多3次拉，least=.25，drag=(obj,j.child)，每次测 opening，释放；达到目标开度后结束。关闭沿负轴推 opening+.003m，测 closed。原 checked 包裹 stability 和 retry。返回 None（原函数）。

## 失败反馈

- 手不空 ValueError；无支撑、不可达或未达 opening/closed 由原宿主失败，移动过程中 ExpertFailed 先释放再传播；不隐式去掉 brace。

## 本次离线覆盖

- 真实 _open/_close 逻辑配 Stub 抽屉、brace/stability、抓/推/拉，开 .05m、关闭推 .053m、最终0；手持物拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实外壳/连接稳定、支撑接触、滑块约束与负载。

## 优点

- 独立 brace 上下文和两空手前置检查，明确绝对开度。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- 支撑/稳定性上下文为 Stub，不能据此判定5mm/2°物理门槛。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-braced-drawer/0.1.0/example.py
python -B -O skills/sim/sim-braced-drawer/0.1.0/example.py
```
