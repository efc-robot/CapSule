# EX001 桌面策略仿真调度

[English](SKILL.en.md)

单右臂实验版本。真机未验证。详细条件、依赖和验证范围见 [清单](skill.yaml)。

调用 `call(task, ctx)`。任务名见下方。ctx 实现原 Table1000 的 skills() 和 solver()，并提供 prepare(plan) 设置抓取模板、初始姿态和仿真参数，confirm(stage, result) 核对每一步，verify(plan) 检查最终目标。三个钩子都必须明确返回 True。位移未完成或观测不符立即抛错。返回已完成阶段列表。

orange-bottle-push, pink-cup-transfer, plush-carrot-transfer

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
