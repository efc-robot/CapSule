# 参与 CapSule 开发

中文版本。English version: [CONTRIBUTING.en.md](CONTRIBUTING.en.md)。

CapSule 通过 Fork 与 Pull Request 接收贡献。仓库公开，合并由指定的维护者审核。

## 同一个动作已有实现，怎么贡献？

| 原则 | 贡献者与维护者的处理方式 |
| --- | --- |
| 优先复用 | 先[按动作查 Capability](library/capabilities.md)，再查[源码](library/source-assets.md)、[场景](library/scenes.md)、[经验](library/experience.md)、[Issue](https://github.com/efc-robot/CapSule/issues) 和 [PR](https://github.com/efc-robot/CapSule/pulls)。已有方案满足条件时直接用，复现结果可单独贡献。 |
| 允许不同路线 | 相同目标可以有多种方法。独立路线用新 ID，说明适用对象、传感器、优缺点及选择条件。 |
| 提炼公共能力 | 局部重合时核对输入输出、单位、起止状态和失败处理。兼容部分复用或提炼为子 Skill，记录实际调用的精确版本。 |
| 保持版本不可变 | 同一路线改进发新版本，保留原目录。新增验证记录可单独写入 Experience，关联原版本和 Scene。 |
| 按证据推荐 | 维护者结合场景、判据和可比证据决定推荐范围。证据不足时并列展示候选，分别标注离线、仿真、真机的验证边界。 |

新增 Skill 或版本的 PR **必须填写**[模板](.github/PULL_REQUEST_TEMPLATE.md)中的“与已有能力的关系”。贡献者同步维护[中文](library/capabilities.md)和[英文](library/capabilities.en.md)动作目录，按目标列出对应环境、层级和版本说明链接。维护者据此检查重合范围和新增价值，缺少比较时请作者补充。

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
- [ ] 使用新的 Skill ID 或新的不可变版本。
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
