# CapSule Agent 工作规范

中文版本。English version: [AGENTS.en.md](AGENTS.en.md)。

CapSule 是面向机器人研究的可执行技能共享基石。仿真与真机的实现分别记录，并通过 Scene 和 Experience 建立关联。

## 修改前

先[按动作检索 Capability](library/capabilities.md)，按环境和 ID 查 [catalog.json](library/catalog.json)。比较已有实现的输入、设备、状态和验收条件，再查关联脚本、场景、经验以及[在研 Issue](https://github.com/efc-robot/CapSule/issues) 和 [PR](https://github.com/efc-robot/CapSule/pulls)。记录候选及精确版本、可复用部分、剩余缺口和选择理由。无法查询的来源标明待查。

先阅读 [仓库入口](README.md)、[Library](library/README.md)、[使用与依赖指南](library/USAGE.md)、[架构文档](docs/ARCHITECTURE.md) 与 [贡献规范](CONTRIBUTING.md)。新增 Skill 之前检索目录，确认是否已有相同技术路线的实现或可复用版本。

从 [全部版本与依赖索引](library/skill-versions.md) 查找入口、清单、说明和证据，机器可读入口为 [usage-index.json](library/usage-index.json)。基础设施脚本与历史实现从 [全部源码](library/source-assets.md)、[用途分类](library/infrastructure-assets.md) 及 [source-assets.json](library/source-assets.json) 检索。按声明依赖、静态 imports、原模块上下文和目标环境准备适配，验证状态以证据为准。

## 资产规则

- Skill 封装可复用的可执行能力，完整任务脚本也可以成为 Skill。基础设施脚本、实验实现和历史源码通过源码 Library 保留，并按实际调用边界逐步封装。
- L0–L4 描述当前封装层次。各任务按观测和控制需求选择分解方式。
- 每个版本记录环境、平台、输入、进入条件、退出条件、失败反馈、覆盖范围、优点、限制与证据。
- 已发布版本保持不可变。修改时建立新版本目录，并精确锁定依赖版本。
- 不同技术路线使用独立 Skill ID，例如 `grasp-geometric` 与 `grasp-visual-servo`。
- 仿真结果只作为仿真证据。真机证据单独登记，未验证的能力保持待验证标记。

## 贡献顺序

动作分类开放扩展。已有分类难以覆盖新的动作目标和验收条件时，按[新增动作类型指南](CONTRIBUTING.md#add-capability)在同一 PR 更新 capabilities/ 领域定义、关联实际用例并解释边界。

同路线改进发新版本，独立路线用新 ID。局部重合时先检查接口、单位和状态是否兼容，再复用或提炼公共子 Skill。新增 Skill 或版本时，填写 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md) 的“与已有能力的关系”，在新清单声明 capabilities 并重建目录。推荐变更需注明可比较的场景和证据。

检索、阅读说明、核对条件、实现、验证、更新文档，再提交 PR。独立研究先在 Fork 中开展。真机执行必须遵守设备现场规程与批准的执行入口。

公开仓库不包含凭据、内部地址、设备密钥、原始私有日志、未取得再分发许可的第三方资产，以及尚未落实权利归属的模型文件。

清单按 `templates/skill.schema.json` 校验，实验版本标注 source-only 或 adapter-required。提交前运行离线、结构、单元测试和生成器一致性及导航检查。

先读[注册规范](docs/REGISTRY.md)，用 `python capsule.py search` 查重。编辑 YAML 输入后运行 `python -B scripts/check_generated.py --write`，核对生成差异。证据追加和推荐变更在已发布版本目录之外完成。
