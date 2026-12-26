<div align="center">

# CapSule

**Code-as-Policy Sim–Real Units with Loop-verified Evidence**

**面向机器人研究与工程开发的可执行技能共享基石**

[项目网站](https://leftseinem.github.io/CapSule/) · **[按动作找 Skill](library/capabilities.md)** · [Library](library/README.md) · [研发 SOP](docs/SOP.md) · [贡献指南](CONTRIBUTING.md) · [English](README.en.md)

</div>

CapSule 用脚本表达机器人操作策略。研究者提供任务目标、场景和成功条件，必要时补充一两条示范。AI Agent 检索已有 Skill，把观测、抓取、对中等动作编排成任务脚本。经仿真或真机验证的技能、场景和经验回到 Library，供下一项任务复用。

## v0.2 · 从动作目标找到可复用的实现

闭爪、夹住物体、抓离桌面各有完成条件。先按动作找候选，再核对执行环境、机器人本体、场景和证据，锁定适用版本。[动作注册表](library/capabilities.md) · [本体、场景变体与证据](docs/REGISTRY.md)

| 想做什么 | 在仓库根目录执行的只读命令 |
| --- | --- |
| 用别名找候选 | `python capsule.py search 抓住 --env sim` |
| 追踪任务计划、共享步骤与底层会话接口 | `python capsule.py tree real/ex001-tabletop` |
| 检查依赖和适配条件 | `python capsule.py doctor real/ex001-tabletop` |

**EX001 桌面案例** · 粉杯和毛绒萝卜共用搬运计划。相关现场记录中，萝卜完成原地抬放，粉杯因画面超时在运动前停止。两项横向搬运仍待真机验收。[任务计划与现场观察](experience/real2sim/ex001-tabletop-transfer.md)

## 两条路径，两个实跑案例

| 案例 | 研发路径 | 观察到的结果 |
| --- | --- | --- |
| **红笔入笔筒** | **直接复用。** 组合已有的观测、接近、抓放和局部纠偏能力，再按真机上的笔和筒口位置调整。 | 完成真机入筒演示。[真机视频](https://leftseinem.github.io/CapSule/assets/videos/real-pen-holder-accelerated.mp4) |
| **颗粒倾倒** | **仿真补齐，再拟合真机。** 在仿真中重建瓶、碗与颗粒，迭代持瓶和倾倒策略，再到真机调整抓取深度并复核持瓶状态。 | 真机观察到颗粒入碗，入碗比例未计数，最后由人取瓶。[仿真视频](https://leftseinem.github.io/CapSule/assets/videos/sim-pour-round5.mp4) · [真机视频](https://leftseinem.github.io/CapSule/assets/videos/real-pour-accelerated.mp4) |

[更多案例与证据边界](docs/CASES.md) · [EX001 场景与 Real2Sim 资产](docs/assets/ex001-65-simulation.md)

## 研发闭环

[![CapSule 研发 SOP：任务分析、仿真开发、真机拟合、泛化验证、能力沉淀](docs/figures/sop-zh.png)](docs/SOP.md)

**任务分析 → 仿真开发 → 真机拟合 → 泛化验证 → 能力沉淀。** 已有技能覆盖任务时，可以直接上真机验证。真机探索暴露能力缺口时，可以回到仿真补齐。试跑中，研究者在关键步骤给 Agent 反馈。跑通后再做一两轮耗时优化，把重复的对中、搬运和状态复核逐步交给局部闭环脚本，固化可复现的方案。

## Library 里有什么

| 资产 | 用途 | 入口 |
| --- | --- | --- |
| **Skill** | 可执行脚本与模块，从读图、控制夹爪到完整任务 | [技能目录](library/skills.md) · [全部版本与依赖](library/skill-versions.md) |
| **Scene** | 重建实验所需的模型、布局、标定与回放输入 | [场景目录](library/scenes.md) · [回放说明](docs/REPLAYS.md) |
| **Experience** | 操作经验、失败现象、迁移方法和证据 | [经验目录](library/experience.md) |

历史脚本、实验实现和基础设施源码也可在 Library 中检索。开发新 Skill 时可以按感知、标定、运动控制、SDK 等用途查找原始实现。[源码索引](library/source-assets.md) · [基础设施源码分类](library/infrastructure-assets.md)

## 从一个新任务开始

1. **给 Agent 任务信息。** 说明机器人、夹爪、传感器、物体和现场布局，给出操作建议与成功条件。[Agent 指南](AGENTS.md)
2. **按动作找候选。** Capability 按抓取、对中、倾倒等动作目标索引 Skill。L0–L4 描述封装粒度，从设备原语到系统编排。Agent 按任务需要混合调用不同层级。[按动作检索](library/capabilities.md) · [笔入笔筒调用树示例](docs/SKILL_TREE.md)
3. **选版本，再组合。** 核对仿真、真机或跨环境标记，查看入口、输入、依赖、适用条件与验证证据，锁定实际调用的版本。实验版本可能需要原宿主或平台适配器。[使用与依赖指南](library/USAGE.md) · [环境](environments/README.md) · [平台](platforms/README.md)

Agent 可直接读取 [Skill 目录 JSON](library/catalog.json)、[版本与依赖 JSON](library/usage-index.json) 和 [源码索引 JSON](library/source-assets.json)。[系统架构](docs/ARCHITECTURE.md)

### 跑一个离线示例

在 Git Bash 中获取代码并运行 [像素误差示例](skills/shared/pixel-error/1.0.0/SKILL.md)。它计算目标中心与夹爪中心的图像偏差，仅依赖 Python 标准库。

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --config core.autocrlf=false https://github.com/efc-robot/CapSule.git
cd CapSule
python -B skills/shared/pixel-error/1.0.0/example.py
```

<details>
<summary>进阶示例：核验 EX001 归档回放</summary>

在 Python 3.12 环境中，从仓库根目录运行以下命令。需安装 Git LFS。验证模式读取归档 Scene，核对三组轨迹的 50 个保存端点。[回放 Skill 与验证范围](skills/sim/ex001-tower-real2sim-replay/0.1.0/SKILL.md)

```sh
git lfs pull --include="scenes/sim/ex001-tower-65/1.0.0/replay/scene.xml" --exclude=""
python -m pip install -r requirements-replay.txt
python -B skills/sim/ex001-tower-real2sim-replay/0.1.0/skill.py --verify
```

[完整环境与校验指南](library/USAGE.md)

</details>

## 一起建设

以倾倒任务为例，Real2Sim 重建现场，传感器工作提供腕部图像和标定，定位模块估计瓶口位置，错误检测检查持瓶是否滑移。任务 Skill 把这些结果串起来，每一段都可以独立贡献给后续研究。

欢迎通过 **Fork → 验证 → PR** 贡献 Skill、Scene 或 Experience。同一技术路线的改进发新版本，已发布版本保留。不同技术路线使用独立 Skill ID。维护者根据适用范围和验证证据审核并更新推荐版本。[贡献规范](CONTRIBUTING.md)

## 许可与致谢

CapSule 独立建设，感谢 Table-1000 为早期研究提供思路与方法参考。源码、Skill、模型及研究资产采用 PolyForm Noncommercial 1.0.0，适用的文档、经验与媒体采用 CC BY-NC 4.0。[许可证](LICENSE) · [来源与致谢](NOTICE) · [交付与验证范围](docs/DELIVERY.md)
