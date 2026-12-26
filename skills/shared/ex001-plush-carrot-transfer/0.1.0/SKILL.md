# EX001 毛绒萝卜抓起后沿 +Y 移动 65 mm

[English](SKILL.en.md)

单右臂实验版本。真机未验证。详细条件、依赖和验证范围见 [清单](skill.yaml)。

从仓库根目录调用。返回新的任务计划，距离单位为米。抓取偏移相对本地标定预抓模板，夹爪值仅供仿真。场景适配器必须检查对象状态与可达性，不满足条件时停止。

```python
from runpy import run_path
plan = run_path("skills/shared/ex001-plush-carrot-transfer/0.1.0/skill.py")["call"]()
print(plan["steps"])
```

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
