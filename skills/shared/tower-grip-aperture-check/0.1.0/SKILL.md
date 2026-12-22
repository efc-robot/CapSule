# tower-grip-aperture-check 0.1.0

[English](SKILL.en.md)

使用原 evidence 函数的按物体临时开度区间，筛查角度开度读数及闭合后变化。

入口 · `skill.py:call(g, kind, arms, close_reference=None)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/65-real/evidence.py) (`grip_check`) · [验证证据](evidence/validation.json)

## 输入与单位

- g：角度开度读数数组（rad），原 station 由手指关节差+.13 rad 得到；左右索引 0/1。kind：long、short、post、cap、roof。
- arms：持物臂索引可迭代对象。close_reference：可选闭合时角度开度参考，索引和单位一致。

## 进入条件

- long/short 必须选取 0、1 两臂，其他物体恰好一臂。闭区间：long/short .40–.66、post .24–.46、cap .31–.49、roof .28–.46 rad；所选读数有限。
- 板件双臂开度差 ≤.085 rad；提供 close_reference 时选取的参考有限，最大绝对漂移 ≤.045 rad。

## 返回与退出条件

- 检查通过返回 None，不输出物理夹爪距离、载荷或成功判据。

## 失败反馈

- Hold(RuntimeError)：持物臂数错误、异常开度、板件开度分歧、闭合后漂移。未知 kind 抛 KeyError；无效索引/类型可能抛 NumPy 异常。

## 本次离线覆盖

- 合成长板下边界 .40 与 .46 及闭合参考通过，单臂 post .24 通过。拒绝错误臂数、越界/非有限读数、.10 rad 板件开度差及 .06 rad 漂移。

## 未验证范围

- 实际物体几何、标定硬件开度反馈、力/接触、载荷支持、目标物体身份及真机/仿真抓取成功。

## 优点

- 独立于机器人宿主检查按物体临时区间及漂移。

## 局限性

- 原区间为打印物体与 G 指的临时范围，不能证明持有目标物体。除索引及臂数检查外，不验证全数组形状或非负有效索引。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/tower-grip-aperture-check/0.1.0/example.py
python -B -O skills/shared/tower-grip-aperture-check/0.1.0/example.py
```

本入口是已抽离的纯计算代码，归档中的其他宿主依赖不会导入。公开源摘要由结构校验核对。
