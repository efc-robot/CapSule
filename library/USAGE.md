# 使用入口与依赖核对

[English](USAGE.en.md) · [返回 Library](README.md)

先[按动作找能力](capabilities.md)，再查[推荐 Skill](skills.md)和[全部版本与依赖线索](skill-versions.md)。版本表提供清单、源码、双语说明、版本目录和证据入口。机器可读版本为 [usage-index.json](usage-index.json)。

基础设施脚本、实验实现、辅助工具和历史源码从 [全部源码索引](source-assets.md) 查找。尚未直接关联 Skill 的源码另有 [用途分类](infrastructure-assets.md)。[source-assets.json](source-assets.json) 可按来源路径、摘要、imports 和 related_skills 检索，[infrastructure-assets.json](infrastructure-assets.json) 可按用途标签检索。

## 如何判断能否使用

选定精确版本，先读 SKILL.md，再核对 skill.yaml 的 entrypoint、inputs、dependencies、skill_dependencies、preconditions、limitations 和 evidence。入口可能是函数、类或脚本，按实际说明准备参数和上下文。实验版本可能需要原宿主或平台适配器。

结合 [环境说明](../environments/README.md)、[平台矩阵](../platforms/README.md) 与 [全部版本依赖表](skill-versions.md) 核对运行条件。静态导入线索覆盖版本包内 Python 文件及清单直接关联的归档源码，可能包含标准库、第三方、可选、局部或原项目模块。导入名与安装包名可能不同，版本和安装来源需结合声明、源码与供应方说明确认。

dependencies 为空时仍需检查说明和源码。静态分析无法完整捕获动态导入、外部程序、模型、SDK 服务及现场数据。部分历史环境仍待恢复。厂商 SDK、RoboDojo Worker、Isaac Sim/Lab、设备配置和 Scene 等依赖须按各版本要求准备，验收范围以证据为准。真机执行前核对设备身份、会话、保护和现场标定。

基础设施源码的 imports、entrypoint、adaptation、verification、publication、来源、许可和关联 Skill 可从源码 JSON 查找。source-only 条目需要进一步检查实际入口、原模块结构、参数及任务状态。先离线阅读和适配，再记录实际运行结果。四份登录相关原件提供公开说明页，使用者自行配置本地凭据。

## 离线入门

安装 Git LFS 以取得大型模型、源码索引、场景 XML 与媒体。完整结构校验需要实际 LFS 对象。仅查看代码时可使用 GIT_LFS_SKIP_SMUDGE=1 克隆，按需获取两份大型源码索引 JSON；离线回放前获取 scene.xml，选择性下载命令见 [主页](../README.md)。

下方克隆参数让 Windows 保留回放记录的 LF 换行，避免校验时出现文件摘要不匹配。该设置仅对本次克隆的仓库生效。

    git lfs install
    git clone --config core.autocrlf=false https://github.com/efc-robot/CapSule.git
    cd CapSule
    git lfs pull
    python -m pip install -r requirements-dev.txt -r requirements-compute.txt
    python skills/shared/pixel-error/1.0.0/example.py
    python -B scripts/check_generated.py
    python -B scripts/verify_capsule.py
    python -B scripts/check_navigation.py
    python -B scripts/verify.py --scope offline
    python -B -m unittest discover -s tests -v

结构及离线检查覆盖源码摘要、版本入口、像素误差与归档回放。单元测试还以普通和优化模式运行 27 个纯计算 Skill 的合成输入示例和 42 个宿主依赖 Skill 的 Mock 契约示例，检查计算结果、拒绝边界、源码哈希及适配入口模块隔离。导航检查遍历从中英文主页可达的 Markdown，核对每个 Skill 版本清单、源码条目与说明链接。原仿真宿主、实时 SDK 和完整任务仍需分别验收。

## Agent 与维护者

从 [AGENTS.md](../AGENTS.md) 进入 Library，读取 catalog.json 选择推荐版本，或读取 usage-index.json 查全部版本及依赖线索。查看精确版本的说明和证据。需要继续开发时，从 source-assets.json 与用途分类找源码及已有 Skill 关联，准备适配环境并提交新版本和真实验证记录。

目录生成顺序为 python scripts/build_library.py、python scripts/build_source_categories.py、python scripts/build_usage_index.py。之后运行 python -B scripts/check_generated.py、python -B scripts/verify_capsule.py 与 python -B scripts/check_navigation.py。版本升级和协作要求见 [贡献规范](../CONTRIBUTING.md)。

## 注册表与命令行

按别名搜索、检查精确版本和依赖，并登记本体、场景变体和验证结果。[v0.2 注册指南](../docs/REGISTRY.md)
