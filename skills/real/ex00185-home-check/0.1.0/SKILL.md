# ex00185-home-check 0.1.0

[English](SKILL.en.md)

归位前检查（仅提取 startcheck）

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/85-real-scan/native_home85.py) (`startcheck`) · [证据](evidence/validation.json)

## 输入与单位

- call(*,guard,bus,r,obs,expected,counts)：通过显式回调绑定归档函数所用全局。guard()、bus() 为原场地检查；r.system.get_static_info(timeout=2).device_sn；obs() 返回 joints、lift_m；expected 为关节名和值（rad）字典；counts 为录制帧计数映射。

## 进入条件

- 先 guard、bus；设备标识等于公开源码占位 CONFIGURE_DEVICE_SERIAL，expected 中所有关节差<.005 rad；abs(lift_m−.5)<.002 m；两夹爪 abs(q)<.02 rad；min(counts)>10。

## 返回与退出条件

- 最后再次 guard 并返回 None。适配器只编译固定摘要的 startcheck 定义，排除归档顶层 SDK 模式切换及 homing，保留源 assert 即使 -O。

## 失败反馈

- 条件不符原函数 AssertionError；缺失键、空 counts、回调或 SDK 调用异常传播。

## 本次离线覆盖

- Mock r/回读/guard/bus，正常调用顺序 guard,bus,guard；帧数 10 与关节偏差拒绝，未调用模式切换或 homing。

## 未验证范围

- 原 guard/bus 的实际实现、真实设备身份、采样/录制健康及归位控制；原脚本完整流程。

## 优点

- 精确复用前置检查且避免执行顶层硬件操作。

## 局限性

- 公开源码固定占位身份，不能用直接导入作为现场归位工具；真实场地身份及全部回调需另行适配审核。本入口不运行归位。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00185-home-check/0.1.0/example.py
python -B -O skills/real/ex00185-home-check/0.1.0/example.py
```
