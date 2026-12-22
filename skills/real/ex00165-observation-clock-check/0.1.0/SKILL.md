# ex00165-observation-clock-check 0.1.0

[English](SKILL.en.md)

八流采样时间与锁存门槛

`partial` · `offline-verified` · `offline-synthetic-example`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk_observation.py) (`Readback`) · [证据](evidence/validation.json)

## 输入与单位

- call() 创建 Readback；实例 check(serial,mode_ok,stamps,now,recording,*,max_age=.30,max_skew=.10)。serial 必须等于归档配置占位标识；mode_ok、recording 必须为 True。
- stamps 字典恰含 head,depth,left,right,left_arm,right_arm,left_grip,right_grip；所有 stamp 与 now 同一 SDK 时钟，单位秒。

## 进入条件

- 所有时间有限、源时间>0；max(stamps)≤now，now−min(stamps)≤max_age，极差≤max_skew；第二帧起各流严格晚于 previous。

## 返回与退出条件

- check 成功返回 None，previous 保存 NumPy 八流值，fault=False；检查开始置 fault=True，失败锁存，需重新完成 SDK 核验后创建实例。

## 失败反馈

- ObservationFault（ValueError）区分设备/模式/录制、缺流、非法时间、旧帧/不同步、重复或倒退、锁存；格式非法可能抛类型异常。

## 本次离线覆盖

- 合成八流两帧通过；重复、锁存后的新帧、0.4 s 年龄、未来帧、缺流、错误标识被拒绝。

## 未验证范围

- 真实 SDK 时钟、设备绑定、帧采集与物理同步、相机标定及执行控制。

## 优点

- 每流严格递增及错误锁存；独立计算无需加载归档机器人标定。

## 局限性

- 适配器仅从哈希固定源码选择 SERIAL/STREAMS/ObservationFault/Readback 定义，避免 robot/vision 的缺失现场标定；原标识是占位，真实站点需另行配置并证明。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-observation-clock-check/0.1.0/example.py
python -B -O skills/real/ex00165-observation-clock-check/0.1.0/example.py
```
