<div align="center">

# CapSule

**Code-as-Policy Sim–Real Units with Loop-verified Evidence**

**面向机器人操作的可执行技能共享基石**

[项目网站](https://leftseinem.github.io/CapSule/) · **[按动作找 Skill](library/capabilities.md)** · [Library](library/README.md) · [研发 SOP](docs/SOP.md) · [贡献指南](CONTRIBUTING.md) · [English](README.en.md)

</div>

研究者和 AI Agent 可以从 CapSule 找到相近的任务，复用已有技能与场景，借鉴前人的实验经验，再针对新任务编排脚本。把验证过的程序、适用条件和失败经验带回 Library，下一位使用者就能接着做。

## 新任务可以从哪里开始？

| 我想做什么 | 可以先用哪些成果 |
| --- | --- |
| 编排机器人任务 | 先找[完整任务](library/capabilities.md#task)，再按需组合[抓取](library/capabilities.md#grasp)、[搬运](library/capabilities.md#transfer)和[放置](library/capabilities.md#place)等技能 |
| 搭建仿真环境 | 复用[机器人模型和桌面场景](library/scenes.md)，参考[场景变体](scenes/variants/)记录新布局 |
| 接入机器人 | 对照[本体配置](embodiments/configurations/)和[平台要求](platforms/README.md)，查找[会话与控制接口](library/capabilities.md#runtime) |
| 开发视觉功能 | 从[观测](library/capabilities.md#observe)、[定位与对中](library/capabilities.md#align)找到实现和[基础设施脚本](library/infrastructure-assets.md#category-perception) |
| 改进已有流程 | 查看[操作经验](library/experience.md)和[验证记录](evidence/)，判断哪些做法适用于当前场景 |
| 复现已有工作 | 从[源码索引](library/source-assets.md)追溯历史实现，查阅[版本依赖](library/skill-versions.md)和[回放说明](docs/REPLAYS.md) |

<details>
<summary><strong>把这段话交给你的 Agent</strong></summary>

```text
请使用 CapSule 完成以下任务。

任务目标和成功条件：【填写】
机器人、夹爪、传感器和现场条件：【填写已知信息】

先读 AGENTS.md 和 library/README.md。查找相近任务、Skill、场景、经验和历史脚本。
核对依赖与证据，说明哪些可以直接用、哪些需要适配、还缺什么。
优先组合已有实现，只为缺口编写新逻辑。在授权范围内完成验证。
交接时列出实际复用的版本、做过的调整、验证结果，以及下一项任务能沿用的内容。
有可贡献的成果时，按 CONTRIBUTING.md 整理 PR 草稿供我审核。
```

</details>

### 两个任务怎样共用一套搬运计划？

[粉杯](skills/shared/ex001-pink-cup-transfer/0.1.0/skill.py)和[毛绒萝卜](skills/shared/ex001-plush-carrot-transfer/0.1.0/skill.py)的任务脚本分别给出对象、抓取偏移和仿真夹爪参数，都调用 [`shared/ex001-transfer@0.1.0`](skills/shared/ex001-transfer/0.1.0/skill.py) 生成同一套八步抓放计划。两项横移仍待真机验证。[现场记录与适用边界](experience/real2sim/ex001-tabletop-transfer.md)

在仓库根目录运行以下只读命令，比较两份计划共用的依赖。

```bash
python capsule.py tree shared/ex001-pink-cup-transfer
python capsule.py tree shared/ex001-plush-carrot-transfer
```

详细用法见[动作注册表](library/capabilities.md)和[本体、场景变体与证据指南](docs/REGISTRY.md)。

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

## 让 Agent 查找并组合技能

1. **给 Agent 任务信息。** 说明机器人、夹爪、传感器、物体和现场布局，给出操作建议与成功条件。[Agent 指南](AGENTS.md)
2. **按动作找候选。** Capability 按抓取、对中、倾倒等动作目标索引 Skill。L0–L4 描述封装粒度，从设备原语到系统编排。Agent 按任务需要混合调用不同层级。[按动作检索](library/capabilities.md) · [笔入笔筒调用树示例](docs/SKILL_TREE.md)
3. **选版本，再组合。** 核对仿真、真机或跨环境标记，查看入口、输入、依赖、适用条件与验证证据，锁定实际调用的版本。实验版本可能需要原宿主或平台适配器。[使用与依赖指南](library/USAGE.md) · [环境](environments/README.md) · [平台](platforms/README.md)

| 想做什么 | 在仓库根目录执行的只读命令 |
| --- | --- |
| 用别名找候选 | `python capsule.py search 抓住 --env sim` |
| 追踪任务计划、共享步骤与底层会话接口 | `python capsule.py tree real/ex001-tabletop` |
| 检查依赖和适配条件 | `python capsule.py doctor real/ex001-tabletop` |

Agent 可直接读取 [Skill 目录 JSON](library/catalog.json)、[版本与依赖 JSON](library/usage-index.json) 和 [源码索引 JSON](library/source-assets.json)。若克隆时跳过了大文件，先用 `git lfs pull --include="library/source-assets.json" --exclude=""` 获取源码索引。[系统架构](docs/ARCHITECTURE.md)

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

欢迎通过 **Fork → 验证 → PR** 贡献 Skill、Scene、Experience 或验证证据。在 PR 里写清复用了什么、适配了哪里、下一项任务可以沿用什么。同一路线的改进发新版本，不同路线使用独立 Skill ID。维护者根据适用范围和验证证据审核并更新推荐版本。[贡献规范](CONTRIBUTING.md)

## 许可与致谢

CapSule 独立建设，感谢 Table-1000 为早期研究提供思路与方法参考。源码、Skill、模型及研究资产采用 PolyForm Noncommercial 1.0.0，适用的文档、经验与媒体采用 CC BY-NC 4.0。[许可证](LICENSE) · [来源与致谢](NOTICE) · [交付与验证范围](docs/DELIVERY.md)
