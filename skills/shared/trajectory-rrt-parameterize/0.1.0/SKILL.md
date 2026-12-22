# trajectory-rrt-parameterize 0.1.0

[English](SKILL.en.md)

对已规划关节路径组织时间参数化并复核限位/碰撞，必要时逐段回退。

入口 · `skill.py:call(planner, path, time_step, check, *, simplify=None)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/table1000-sim/planning/rrt.py) (`parameterize`) · [验证证据](evidence/validation.json)

## 输入与单位

- planner：提供 joint_limits N×2、move_group_joint_indices 及 TOPP(path,time_step) 的对象，TOPP 返回 times、positions、velocities、accelerations、duration。path：按运动组顺序的非空路点矩阵，位置单位随 planner（旋转关节 rad）。
- time_step：正控制周期，使用规划器时间单位（原规划上下文为秒）。check(rows)：返回碰撞对，空表示通过。simplify：可选路径简化回调。

## 进入条件

- 调用者提供形状正确路径及关节顺序/限位一致的规划器和碰撞检查。原路径须有限、在限位内、check 返回无碰撞。调用者提供的 simplify/check 应真实保持/检查几何。

## 返回与退出条件

- 成功字典 status=Success、time、position、velocity、acceleration 数组、duration、timing（stationary/cubic/linear segments）；非静止成功另含 waypoints。限位为选定关节单位，速度/加速度是对应单位每时间及每时间平方。
- 先查原限位/碰撞，默认简化时检查捷径；调用 TOPP，若时间样本越界或碰撞则逐两点段重试，拼接排除重复段首样本并复核。静止路径返回 duration 0 和零导数。

## 失败反馈

- 失败字典 status/reason 为 joint_limit（stage raw/timed、q、limits），path collision（stage、collisions），或 TOPP RuntimeError 的 time_parameterization。无效数据或回调可能传播其他异常。

## 本次离线覆盖

- 注入确定性 TOPP 替身：3 路点默认捷径到 2 点、时长1；合成超限时序触发两段回退，保留3点与时间 [0,1,2]、时长2、3次 TOPP 调用。
- 静止时长0；原限位/碰撞与合成 TOPP RuntimeError 返回对应失败状态。

## 未验证范围

- 实际 MPlib TOPP 时序、OMPL/RRT 路径搜索（独立 plan_rrt）、物理轨迹动力学、速度/加速度限位验证、真实碰撞场景及机器人执行。

## 优点

- 复核原路径与时序样本，三次时序无效时回退分段路径时序。

## 局限性

- 离线示例用模拟规划器/碰撞回调测试组织逻辑，不验证真实 TOPP 算法。实际运动需要真实规划器/场景适配，除回调能力之外不保证连续碰撞或动力学。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/trajectory-rrt-parameterize/0.1.0/example.py
python -B -O skills/shared/trajectory-rrt-parameterize/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
