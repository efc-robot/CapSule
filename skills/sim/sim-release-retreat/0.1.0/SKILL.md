# sim-release-retreat 0.1.0

[English](SKILL.en.md)

解除持物并撤离

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/skills/__init__.py) (`release`) · [证据](evidence/validation.json)

## 输入与单位

- ctx：Table-1000 expert context，ctx.skills() 返回场景 Skills，ctx.solver(arm) 返回运动求解器；臂名、物体/part/body 名须与场景一致。
- release(ctx,arm)：公开入口仅 arm；原 Motion.release(arm,upward=0.,backoff=0.,settle=0.) 支持垂直/后退 m 与等待 s，公开入口使用默认值。

## 进入条件

- arm 必存在于 held（原 pop），包含 grasp.open_gap(m)、target.names、carried/riders、carry_permissions、supports；solver 有 detach、open、sync、TCP、路径规划。

## 返回与退出条件

- 先 pop/开手至 grasp.open_gap，去重 detach 物体/载荷/riders 并取消 carry_permissions，sync；默认优先沿 TCP 负X 后撤 .05/.03m（无 lift 再 lift），RRTConnect、短 .02m 后撤再上、或垂直备用；finally 取消 target/carried/riders/supports 指尖许可。公开返回 None。

## 失败反馈

- arm 未持 KeyError；规划失败传播但 finally 结束许可，完全撤离失败前物体可能已释放。

## 本次离线覆盖

- 实际 Motion.release 与固定 standoff，Mock detach box、首选后退 −.05m、许可清理；模拟撤离拒绝仍清理许可。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实夹爪释放/负载、避障、多路线及物理撤离。

## 优点

- 解除规划 attachment 与 finally 权限清理。

## 局限性

- 本次通过哈希固定原入口与指定归档方法（如有），原生 ctx、规划、世界与物理回读为合成 Stub，trace=None；未实际规划或运动。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/sim-release-retreat/0.1.0/example.py
python -B -O skills/sim/sim-release-retreat/0.1.0/example.py
```
