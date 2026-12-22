# sim-bimanual-handover 0.1.0

[English](SKILL.en.md)

保持物体的双手交接

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`handover`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- handover(ctx,obj,*,to=None,need=None)：obj 已持物体；to 为接收臂，None 从其余臂或 need.arms 选；need 可为 InHand 后续持形要求。

## 进入条件

- holding(obj) 必有 giver；loaded container 的 held['riders'] 非空拒绝；carried parts 扩展 target.names。接收规划世界临时允许物体与 giver 指尖接触。

## 返回与退出条件

- 原 Handing.hand_over 尝试有限 handoff 候选，giving RRTConnect 到姿态；按实际对象位姿重算接收 grasp，预抓取 .05m、闭合检查 held 后才 attach、release giver。返回 arm,giver,grasp,tcp_object（接收 TCP 相对物体4×4）,pose（交接位姿4×4）。finally 恢复接收侧临时许可。

## 失败反馈

- 未 held/装载容器 ValueError，无可达交接 Unmet，闭合失败 ExpertFailed；宿主错误传播。

## 本次离线覆盖

- 实际 Handing.handover 委托 Stub hand_over，left→right，许可恢复；loaded riders 拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实接收规划、闭合和交接载荷。

## 优点

- 先接收成功再释放，临时碰撞许可 finally 结束。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。
- hand_over 运动执行为 Stub。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-bimanual-handover/0.1.0/example.py
python -B -O skills/sim/sim-bimanual-handover/0.1.0/example.py
```
