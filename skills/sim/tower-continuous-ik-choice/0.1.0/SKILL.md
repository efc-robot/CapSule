# tower-continuous-ik-choice 0.1.0

[English](SKILL.en.md)

多解 IK 连续性筛选

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/multisolution.py) (`choose_continuous_candidate`) · [证据](evidence/validation.json)

## 输入与单位

- choose_continuous_candidate(planner,goal_tool_poses,current_state,current_q,nearest_legal,limits,diagnose=lambda row:None)。planner.ik_solver.config.num_seeds、solve_pose、active_joints_name；goal/current_state 为已完成世界/基座转换的原 solver 对象，current_q rad；limits 给 nearest_legal（joint types、URDF/hard/soft limits）。

## 进入条件

- num_seeds=32；实际调用 solve_pose(...,return_seeds=32)，结果 js_solution.position 张量 shape=(1,32,N)、success=(1,32)，可选 feasible 同 shape；joint_names 唯一且覆盖 active 顺序，长度与 current_q 相符。

## 返回与退出条件

- 取成功且 feasible 候选，按 active names 重排，nearest_legal 归一化，ValueError 候选拒绝。max(abs(q-current_q))≤.20rad 才接受；按 (最大变化,L2范数,候选号) 排序，返回选定 q ndarray。diagnose 含 candidate,accepted,raw,normalized,max_delta,detail 或 reason。

## 失败反馈

- seed 数/shape/名称/feasible 错 ValueError；无结果或连续合法候选 RuntimeError；真实 solver/回调错误传播。

## 本次离线覆盖

- Stub 32-seed tensor 输出、反序名称、真实 nearest_legal（2π 代表），第2候选因 feasible=false 排除，选 [.05,.07]rad；无可行候选及16 seeds 拒绝。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实 Curobo GPU solver 输出、姿态转化、候选可行性及连续路径碰撞。

## 优点

- 保留候选轴/名称和连续性排序，不丢弃其他成功解。

## 局限性

- 实际入口调用 planner.ik_solver.solve_pose，故 adapter-required；本次 mock 只验证选择器消费候选的契约，不运行 IK 求解。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-continuous-ik-choice/0.1.0/example.py
python -B -O skills/sim/tower-continuous-ik-choice/0.1.0/example.py
```
