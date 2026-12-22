# tower-structure-strategy 0.1.0

[English](SKILL.en.md)

按角色构建搭塔 S2 编排

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/experts/robodojo_tower/tower_cap/tower_strategy.py) (`run`) · [证据](evidence/validation.json)

## 输入与单位

- run(env,emit,last,out)：原 scene_adapter.build_runtime 读取 reset_asset_binding.json、continuous_states.jsonl 与 geometry_assets/inherited_grasp_template；env 单原生环境，emit S0、last 前一指令、out 同 job。

## 进入条件

- 原 build_runtime 绑定 block_<category>_<instance>，reset 各底面推断 table 中位，误差≤.004m；末6历史状态 adopt_entry。structure_plan 需4 cube(category2)、2 board(0/4按宽)、cap1、roof3，按实测保留已完成支撑、匹配持物入口及前置支持。
- 基座宽跨 .8×大板宽、上层支撑 .74×小板宽；无已保留时检查 future pickup sweeps 与 joint group placement；目标/支持依次底两块、base_bridge、middle 两块、upper_bridge、cap、roof；结构计划世界 xyz(m),wxyz。

## 返回与退出条件

- run 跳过 preserve 并记录；双臂调用 place_board_bimanual，单臂 pick_place_block（空 supports allow_table、base/middle yaw [0,90,−90,180]及 upright free、cap/roof [0,180]、全部 return_home）；每完成 atom 持久化 tower_plan_progress.json，whole_tower_complete=false。
- 全部子 completed 后最多 min(30,remaining budget) 原生 final observation，若 end 提前停；返回 results,native_end_flag,native_success（宿主原生 flags），不重新定义成功。

## 失败反馈

- 子状态非 completed 返回 S1_stopped,reason,stage,results,native_steps；场景资产/角色/前置不符 build_runtime/structure_plan 抛异常。

## 本次离线覆盖

- 真实 S2 run 配 Stub runtime/role plan/两个 S1 child：preserve 跳过、single base 与 paired 顺序正确、4 budget observations、native_success=false；第1 child 拒绝即 S1_stopped、零观察。

## 未验证范围

- 真实 Isaac Sim/RoboDojo 原宿主、动力学、接触/碰撞、感知与原生任务闭环均未验收。
- 真实角色/几何计划、完整八原子动作、资产、原 native reward。

## 优点

- 明确单/双臂分发、保留现存结构、子失败停止及原生成功权威。

## 局限性

- 本例 build_runtime/structure_plan/S1 动作作为 Stub，不重建实际搭塔资产或完整角色规划。原真实 geometry_assets 等需宿主提供。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成数据或本地 Mock 宿主，两种模式均执行显式检查。

```sh
python -B skills/sim/tower-structure-strategy/0.1.0/example.py
python -B -O skills/sim/tower-structure-strategy/0.1.0/example.py
```
