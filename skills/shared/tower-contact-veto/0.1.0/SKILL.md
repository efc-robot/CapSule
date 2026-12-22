# tower-contact-veto 0.1.0

[English](SKILL.en.md)

汇总各侧接触证据与 adjust 标记，保留未知证据。本入口是抽离的纯 contact_veto 函数。

入口 · `skill.py:call(measurements)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/65-real/align_contact.py) (`contact_veto`) · [验证证据](evidence/validation.json)

## 输入与单位

- measurements：侧别到观测记录的映射。各记录可包含 contact 字典及 status（如 adjust、no_veto、unknown）、可选原字段/原因。通常侧别为 left/right。

## 进入条件

- 已有 contact 字典必须包含 status。调用者提供已观测证据；本入口不计算图像几何，也不强制两侧齐全。

## 返回与退出条件

- 返回字典 adjust（contact.status==adjust 的侧别列表，按迭代顺序）及 arms（原接触记录，无 contact 时为 {status: unknown}）。可选字段的单位/坐标系保持原样。

## 失败反馈

- 已有 contact 缺少 status 时抛出 KeyError；格式错误可能抛出 TypeError/AttributeError。unknown 保留，不表示已证明接触。

## 本次离线覆盖

- 左侧 adjust/short_capture 且右侧缺失时 adjust=[left]、右侧 unknown；no_veto 加 unknown 时 adjust 为空且保留 unknown；拒绝无 status。

## 未验证范围

- 上游 capture_screen 图像边缘几何、深度/覆盖、物理接触、载荷分担和真机/仿真抓取或闭合授权。

## 优点

- 无需机器人依赖，保留提供的侧别标志与详情。

## 局限性

- adjust 为空不代表闭合成功。未验证侧别数量、值域、物理单位或坐标系。抽离实现避免导入归档机器人模块。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/tower-contact-veto/0.1.0/example.py
python -B -O skills/shared/tower-contact-veto/0.1.0/example.py
```

本入口是已抽离的纯计算代码，归档中的其他宿主依赖不会导入。公开源摘要由结构校验核对。
