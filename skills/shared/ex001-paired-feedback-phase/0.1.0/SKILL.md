# ex001-paired-feedback-phase 0.1.0

[English](SKILL.en.md)

根据实测进度与双臂相对间距误差选择无量纲公共搬运相位。

入口 · `skill.py:call(previous, candidate, progress, length, error)`

状态 · `partial`, `offline-verified`
[清单](skill.yaml) · [入口源码](skill.py) · [归档函数](../../../../archive/source/65-real/paired_feedback_lean.py) (`choose_phase`) · [验证证据](evidence/validation.json)

## 输入与单位

- previous、candidate：无量纲相位，0 ≤ previous ≤ candidate ≤ 1，由调用者提出候选相位。
- progress：平均 TCP 位移沿段方向的有符号投影（m）；length：段位移长度（m）；error：相对 TCP 间距误差范数（m）。

## 进入条件

- 输入为上述范围内有限标量，length 为正且 error 非负。原 run 限制 .001 < length < .32 m，并由双臂运动学计算进度和误差；choose_phase 自身不验证参数。

## 返回与退出条件

- 返回标量相位：error ≥ .008 m 时保持 previous；否则 cap=(max(progress,0)+.009)/length。候选平滑相位不超过 cap 则前进，前一相位已达 cap 则保持；其余情况二分 14 次取可达下界。smooth(u)=u³(10+u(−15+6u))。

## 失败反馈

- 保持相位以 previous 返回，不抛出异常。无效输入没有预检（length 为零可能除零）。

## 本次离线覆盖

- 四组合成测试：误差恰为 .008 m 保持 .2；候选 .6 可达；cap .5 在 [0,1] 二分得到 .5；负进度且 cap 低于前一相位时保持 .4。

## 未验证范围

- 双臂 FK/雅可比纠偏、夹爪回读、跟踪时限、碰撞/力检查、真机或仿真搬运。

## 优点

- 有效输入下确定性限制相位推进；所选函数无运动或时钟访问。

## 局限性

- 仅选择相位。原 run 承担关节/轨迹限制、运动学、检查与回调。无效相位区间由调用者负责。

## 离线运行

从仓库根目录使用 Python 3.12，在安装 requirements-dev.txt 与 requirements-compute.txt 的环境运行。示例构造合成数据并显式校验结果。

```sh
python -B skills/shared/ex001-paired-feedback-phase/0.1.0/example.py
python -B -O skills/shared/ex001-paired-feedback-phase/0.1.0/example.py
```

入口通过 capsule_loader 校验归档源码公开 SHA-256 并在调用期间恢复模块别名与导入路径。
