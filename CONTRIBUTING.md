# 参与 CapSule 开发

中文版本。English version: [CONTRIBUTING.en.md](CONTRIBUTING.en.md)。

CapSule 通过 Fork 与 Pull Request 接收贡献。仓库公开，合并由指定的维护者审核。

## 同一个动作已有实现，怎么贡献？

| 原则 | 贡献者与维护者的处理方式 |
| --- | --- |
| 优先复用 | 先[按动作查 Capability](library/capabilities.md)，再查[源码](library/source-assets.md)、[场景](library/scenes.md)、[经验](library/experience.md)、[Issue](https://github.com/efc-robot/CapSule/issues) 和 [PR](https://github.com/efc-robot/CapSule/pulls)。已有方案满足条件时直接用，复现结果可单独贡献。 |
| 允许不同路线 | 相同目标可以有多种方法。独立路线用新 ID，说明适用对象、传感器、优缺点及选择条件。 |
| 提炼公共能力 | 局部重合时核对输入输出、单位、起止状态和失败处理。兼容部分复用或提炼为子 Skill，记录实际调用的精确版本。 |
| 保持版本不可变 | 同一路线改进发新版本，保留原目录。复现结果追加到 Evidence，关联原版本和 Scene。解释与操作建议写入 Experience。 |
| 按证据推荐 | 维护者结合场景、判据和可比证据决定推荐范围。证据不足时并列展示候选，分别标注离线、仿真、真机的验证边界。 |

新增 Skill 或版本必须填写 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md) 的“与已有能力的关系”。CI 列出同动作下的候选实现，维护者比较输入、判据、方法和新增证据。

## 怎样说明复用价值

在 PR 中用一个具体例子说明原有实现帮你完成了哪一段、你的改动解决了什么、下一位使用者可以在哪些条件下沿用。若只贡献复现记录，给出原版本、场景、判据和结果即可。

> 粉杯和毛绒萝卜都调用 `shared/ex001-transfer@0.1.0` 生成八步抓放计划。各自的任务脚本提供物体参数。后续接入相似物体时，可参考这套顺序，先核对支持的对象类型、抓取偏移与现场适配。现有证据覆盖离线计划，横移仍待真机验证。

<a id="add-capability"></a>

## 如何新增动作类型

任何贡献者都可在同一 PR 中提出新动作和首个 Skill 或脚本。先查别名、相关脚本与在研 PR。现有动作加参数能表达相同成功条件时复用动作 ID。例如视觉抓取可复用 `grasp-object`，按目标扭矩旋紧可提出独立判据。

新动作写入 `capabilities/` 的双语领域定义，在 PR 解释与最近动作的差异。已有动作只需在新增 Skill 清单填 `capabilities`。同路线增加第二个版本时，通过独立推荐文件明确默认版本。运行 `python -B scripts/check_generated.py --write` 并提交自动生成的差异。[完整规则与模板](docs/REGISTRY.md)

## Skill 与基础设施脚本

Skill 可以是底层原语、局部技能、组合流程或完整任务。一个任务可以在不同阶段使用不同粒度，细粒度 Skill 也可以独立调用。

暂时依赖原项目上下文的实验脚本可以按基础设施源码贡献。请写清用途、来源、依赖、适配条件和暂未封装的原因，并在 Library 中提供检索入口。

## Skill 命名与版本

同一技术路线的改进使用新版本。不同技术路线使用不同 Skill ID，例如 `grasp-geometric`、`grasp-visual-servo`、`grasp-learned-policy`。同一路线的不同实现不要混在同一个版本号序列中。

已发布版本禁止覆盖或删除。修改时复制源版本目录，记录来源版本，形成新的版本号。

```text
grasp-visual-servo/
├── 1.0.0/
├── 1.1.0/
└── README.md
```

## 版本目录

```text
<skill-id>/
├── README.md
└── <version>/
    ├── skill.py
    ├── skill.yaml
    ├── SKILL.md
    ├── SKILL.en.md
    ├── example.py
    └── evidence/
        └── validation.json
```

有离线行为或回归问题的 Skill 应附测试。真机证据可以链接本地或外部证据索引，大型录像与轨迹通过资源管理，不要求塞入 Git。

## 版本依赖示例

以下片段展示上层 Skill 调用像素误差计算时如何锁定版本。完整字段见[清单模板](templates/skill.yaml)。

```yaml
skill_dependencies:
  - shared/pixel-error@1.0.0
```

## PR 检查清单

- [ ] 已在 Library 中检索并优先复用。
- [ ] 已说明下一项任务可复用的内容、入口和限制。代码变更已按路线选择新 ID 或新版本。
- [ ] 说明了环境、层次、条件、输出、依赖、覆盖范围、限制与证据。
- [ ] 提供了声明环境下的运行示例或命令。
- [ ] 仿真证据与真机证据分别标注。
- [ ] 没有写入密钥、内部地址和私有设备信息。
- [ ] 更新了 Library，并关联相关 Scene 或 Experience。
- [ ] 旧版本仍然可见且可加载。

## Fork 流程

1. Fork `https://github.com/efc-robot/CapSule`。
2. 在 Fork 中创建研究分支。
3. 以一个目标为单位，贡献 Skill、基础设施脚本、Scene 或 Experience。
4. 运行离线检查并更新目录。
5. 向主仓库提交 Pull Request。
6. 由指定维护者审核并合入。

个人研究、不同机器人路线或长期实验均可使用 Fork。发布到能力目录的正式版本需要满足上述约定。

## 清单分级与自动验证

所有版本填写 license、ownership、description_en、description_zh、execution_status、入口、证据及准确的依赖版本。实验性来源按 source-only 或 adapter-required 标记，实际已验证的离线包按 offline-verified 标记。实验细节与运行示例逐步补齐。参照 [清单模板](templates/skill.yaml)，按 [使用与依赖指南](library/USAGE.md) 的顺序运行三个目录生成脚本，再运行 `python -B scripts/verify_capsule.py`、`python -B -m unittest discover -s tests -v`、`python -B scripts/check_generated.py` 和 `python -B scripts/check_navigation.py` 后提交 PR。
