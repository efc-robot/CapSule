# EX001 右臂抓放流程

[English](SKILL.en.md)

单右臂实验版本。真机未验证。详细条件、依赖和验证范围见 [清单](skill.yaml)。

调用 `call(obj, offset, finger)`。输入物体 cup 或 plush、三维抓取修正（米）和模拟指关节参考值（弧度）。返回开爪、下降、闭爪、抬升、横移、放下、释放和撤离八步。调用方先进入预抓位。未知物体抛出 ValueError。模拟关节值禁止直接用于 SDK。

```bash
python -B -m unittest discover -s tests -p test_ex001_tabletop.py
```
