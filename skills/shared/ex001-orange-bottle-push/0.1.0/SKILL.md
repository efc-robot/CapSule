# EX001 橙瓶直立沿 −Y 推移 80 mm

[English](SKILL.en.md)

单右臂实验版本。真机未验证。详细条件、依赖和验证范围见 [清单](skill.yaml)。

从仓库根目录调用。返回新的任务计划，距离单位为米。指尖起点相对瓶心，终点相对目标，Z 从桌面起算。仅覆盖直立推移。场景适配器必须检查对象状态与可达性，不满足条件时停止。

```python
from runpy import run_path
plan = run_path("skills/shared/ex001-orange-bottle-push/0.1.0/skill.py")["call"]()
print(plan["steps"])
```

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
