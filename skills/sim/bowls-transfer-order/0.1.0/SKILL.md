# bowls-transfer-order 0.1.0

[English](SKILL.en.md)

三碗转移顺序距离代理

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/integrations/robodojo/worker_skills/bowls/order_selector.py) (`select_order`) · [证据](evidence/validation.json)

## 输入与单位

- object_xy 与 target_arm_base_xy：名称到共同世界 XY（m）的映射，恰好三物体、至少一目标臂。

## 进入条件

- 各元组长度2且有限，可转 float；按字符串标签排序消除并列歧义。

## 返回与退出条件

- 每物体最近臂参考按 (距离,臂名) 最小；枚举每个底碗，另两物体按其参考臂到该底碗的距离， score=(最大,总和,底标签) 最小；较远先低层堆放，等距源标签排序。返回 rule、原坐标、reference_arms、candidates、bottom、transfer_plan 两个 [source,support]、arm_choice_is_proxy_only=true、reachability_or_collision_guaranteed=false。

## 失败反馈

- 三物体/臂缺失、非有限 XY 或无效转移链 ValueError。

## 本次离线覆盖

- 对象 x=0,.3,.6，臂 x=0,.6，底 bowl1，顺序 bowl0→bowl1、bowl2→bowl0，中间等距选择 left；NaN 拒绝。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 实际 IK、碰撞、抓取稳定性及顺序任务成功。

## 优点

- 确定性枚举三种底碗及透明评分。

## 局限性

- 距离代理不强制真实手臂选择，不保证可达或碰撞。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/bowls-transfer-order/0.1.0/example.py
python -B -O skills/sim/bowls-transfer-order/0.1.0/example.py
```
