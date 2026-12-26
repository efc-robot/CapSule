# CapSule v0.2 · 资产注册和检索

[English](REGISTRY.en.md) · [按动作查找](../library/capabilities.md) · [贡献流程](../CONTRIBUTING.md)

## 从任务到候选

在仓库根目录用 Python 3.12 查询，输出 JSON。命令只读目录与本机依赖信息，执行任务另需目标环境。普通检索使用标准库。源码搜索依赖 Git LFS 的 `library/source-assets.json`。

```bash
python capsule.py search "抓住" --env sim
python capsule.py search --capability pick --execution adapter-required
python capsule.py search "搬运计划" --embodiment ex001-dual-g --level L3
python capsule.py search "wrist" --include-source --limit 10 --offset 0
python capsule.py search --kind variants
python capsule.py search "pink-cup" --kind observations
python capsule.py inspect shared/ex001-pink-cup-transfer@0.1.0
python capsule.py tree real/ex001-tabletop
python capsule.py doctor real/ex001-tabletop
python capsule.py doctor
```

检索支持中英文、动作别名、ID 和描述。`--kind` 还支持 domains、scenes、embodiments、experience。源码只在未指定层级、本体和平台时参与检索。`--env real` 只筛真机，实现与共享计划可分别查。硬件初筛使用已声明的平台和可用臂数。传感器、控制方式、坐标系、依赖、现场标定与设备状态仍需逐一核对。`doctor` 提示缺失文件、模块和适配条件，动态加载、服务可用性与现场状态需要在目标环境确认。

`环境/ID@版本` 唯一定位一个版本。省略版本时取登记默认项。同名跨环境时写全环境。`tree` 展示版本锁定的依赖图，包含运行时择一使用的分支。`inspect` 的 observations 仅关联选中版本，family_capabilities 表示当前实现所属的动作组。

## 一个 PR 应该写什么

| 情况 | 编辑入口 | 判断规则 |
| --- | --- | --- |
| 已有目标、不同方法 | [Skill 模板](../templates/skill.yaml) | 在新包声明 `capabilities: [grasp-object]`。不同技术路线使用独立 ID，已发布目录只读。 |
| 新叫法或新目标 | [动作领域示例](../capabilities/grasp.yaml) | 同义词加入 aliases。新增动作给出唯一 ID、中英文名称、双语验收条件和真实实现或归档脚本。所有贡献者都能提出新领域或动作。 |
| 增加或切换版本 | [推荐配置](../registry/recommendations/real/ex00165-vendor-sdk-service.yaml) | `registry/recommendations/<环境>/<ID>.yaml` 写 skill、version、reason。多版本明确选定默认项，回滚改此记录。依赖仍锁定精确版本。 |
| 更换机器人、夹爪或传感器 | [本体组合](../embodiments/configurations/ex001-dual-g.yaml) | 用 ID@版本引用独立机器人、夹爪和传感器。相同组合复用配置，标定与凭据在本地管理。 |
| 改物体或初始布局 | [场景变体](../scenes/variants/pink-cup-desktop.yaml) | 引用基础 Scene 与本体版本，明确物体、初态、坐标系、目标和标定要求。 |
| 复现、失败或停止 | [离线证据](../evidence/offline/tabletop-plans.yaml) · [现场观察](../evidence/real/pink-cup-desktop.yaml) | 每次试验新增独立 YAML，绑定精确 Skill、判据、结果、介入方式和来源。真机和仿真填写本体及变体。 |
| 解释失败或迁移方法 | [桌面经验](../experience/real2sim/ex001-tabletop-transfer.md) | 记录任务目标的变化、可观察结果及适用边界。 |

新动作填写在 `capabilities/<领域>.yaml` 的 actions 中。领域包含 id、zh、en、owner 和 source_category，后者对应基础设施分类。旧包通过领域文件的 skills 列表映射到环境与 ID，新包在版本清单声明动作。只有脚本时可使用 sources 字段。示例片段展示一种尚未登记的形式，提交前请换成真实用例。

```yaml
- id: tighten-to-torque
  zh: 按扭矩旋紧
  en: Tighten to target torque
  aliases: [定扭锁紧]
  success_zh: 实测扭矩落入任务容差
  success_en: Measured torque is within task tolerance
  skills: [sim/example-tightening]
```

新本体和变体使用新文件名与新版本，保留旧文件。证据文件放在 `evidence/{offline,sim,real}/`。结果可用 passed、partial、failed、stopped。scope 与目录一致时，source_sha256 应为公开 artifact 文件摘要。field-observation 专用于历史真机观察，摘要指向本地原始实验说明，artifact 链向脱敏说明，只能作为背景证据。追加记录不自动变更成熟度或推荐版本。

## 维护与审核

安装[开发依赖](../library/USAGE.md)。编辑源清单后执行以下命令。最后一条使用本地已同步的主分支作为基线。

```bash
python -B scripts/check_generated.py --write
python -B scripts/check_generated.py
python -B scripts/verify_capsule.py
python -B scripts/check_navigation.py
python -B -m unittest discover -s tests -v
python -B scripts/check_contribution.py origin/main
```

把生成差异随 PR 提交。并发修改发生冲突时，先对齐来源清单再重建双语目录和网站索引。CI 对照基线保护历史文件，检查别名冲突、悬空引用和依赖环，在任务摘要列出同动作候选。维护者复核动作语义、证据可比性及新增价值。
