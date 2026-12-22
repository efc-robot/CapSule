# isaac-contact-observer 0.1.0

[English](SKILL.en.md)

接触报告区间和法向冲量

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/table1000-sim/sim/isaaclab/contacts.py) (`Contacts`) · [证据](evidence/validation.json)

## 输入与单位

- call(labels,watched,dt,device='cpu')：prim 路径前缀到标签字典、监视标签前缀迭代器、physics dt（秒）、cpu 或 GPU 设备。返回 Contacts。

## 进入条件

- 原宿主需 carb/omni.physx，CPU 回调 pxr.PhysicsSchemaTools；GPU 需 omni.usd、UsdPhysics 和 SimulationManager。绑定 env_0 身体；原初始化打开 PhysX contact processing，订阅报告/步事件。

## 返回与退出条件

- on_step 增加时间；label 匹配首个 prim 前缀，机器人/物体 part 保留名称，table/ground 保持整体。CPU 按 watched 任一侧筛选，法向冲量为各点 abs(impulse·normal) 之和（N·s）；非 LOST 且 min separation<.0005 m 才触碰；按排序标签 pair 记录 start/end 秒、phase、max_penetration_m，surface_contacts 以 collider pair 记录位置/法向/冲量/分离。
- GPU 从详细 contact tensors 得 forces/positions/distances/counts/starts，abs(force)×dt 记冲量；intervals() 未关闭项 end=None；take_impulses() 返回并清空；observe_impulses 临时观察，不消耗；close 释放订阅引用，clear 清区间/冲量/表面并将时间归零。

## 失败反馈

- 未监视 pair 忽略，未触碰/LOST 关闭区间；宿主、回调和数据格式异常传播，未提供全面输入验证。

## 本次离线覆盖

- Mock CPU 订阅，t=.01 报告 −.002 m、t=.02 分离 .001 m，区间 [.01,.02]、最大穿透 .002 m、总法向冲量4 N·s，未监视 pair 忽略，读取清空。

## 未验证范围

- 未连接 Isaac Sim/RoboDojo 原宿主，未运行实际动力学、接触、相机/关节传感器或任务闭环。
- 真实 CPU/GPU 报告、GPU tensor 分支和多 collider 状态。

## 优点

- 保留时间区间、分离与冲量，不把接触 offset 本身视作触碰。

## 局限性

- 仅验证本次合成宿主回调、输入检查及返回契约。
- 标签 pair 合并报告，真实接触覆盖/力学和 GPU 需原宿主确认。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt。示例使用合成输入或本地 Mock 宿主，显式检查在优化模式也生效。

```sh
python -B skills/sim/isaac-contact-observer/0.1.0/example.py
python -B -O skills/sim/isaac-contact-observer/0.1.0/example.py
```
