# 运行环境与依赖

中文版本。English: [README.en.md](README.en.md)。

环境分为已验证、部分可用、外部待安装和未核验。此目录记录如何准备依赖，不代表供应商 SDK 或大型宿主软件可以公开再分发。

| 环境 | 已观察或声明的版本 | 状态与证据 |
| --- | --- | --- |
| 归档回放 | Python 3.12.7、NumPy 1.26.4、MuJoCo 4.0.1 | 已验证，见 `requirements-replay.txt` 和回放 Skill 的证据 |
| 几何/计算 | NumPy 1.26.4、SciPy 1.13.1、Pillow 10.4.0、OpenCV 4.10.0、threadpoolctl 3.5.0 | `requirements-compute.txt` 固定基础依赖并通过导入检查；各 Skill 按声明和证据验收 |
| Isaac Sim/Lab | Python 3.11、Isaac Lab 2.3.2.post1、Isaac Sim 5.1.0、PyTorch 2.7.0、CUDA 12.8 | 来自原项目约束；当前审计环境未安装，未执行验证 |
| RoboDojo | 原 Worker Runtime、SharedSkills、场景几何与历史数据 | 外部依赖未随仓库完整分发 |
| EX001 厂商 SDK | 原归档运行记录中出现 SDK 1.0.9；当前未导入 SDK | 只有调用层源码，未连接硬件 |

## 最小复现

[使用与依赖核对](../library/USAGE.md) · [全部版本依赖线索](../library/skill-versions.md)。静态 imports 和声明依赖用于环境排查，部分原模块、SDK、数据及动态加载依赖仍需按实际宿主恢复。

```text
python -m pip install -r requirements-replay.txt
python scripts/verify.py --scope offline
```

`environments/isaac-sim.constraints.txt` 是来源约束记录，不是已验证的环境锁。使用仓库固定依赖可重建离线归档回放、`pixel-error` 示例和 27 个 Skill（11 shared、16 real/sim）的合成输入计算示例，均保持 partial 状态。另 42 个宿主依赖 Skill 有离线 Mock 契约示例且保持 experimental/adapter-required。原规划器、感知链路及真机与仿真闭环仍需各自验收。

开发/结构/站点验证依赖：`pip install -r requirements-dev.txt`；离线几何计算可安装 `requirements-compute.txt`。Isaac、RoboDojo 与 SDK 仍依赖批准的外部运行时。
