# ex00165-motion-guard 0.1.0

[English](SKILL.en.md)

审核并预检候选控制阶段

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.prepare`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- command 字典为 sdk65_motion.check_shape 定义的固定类型；source_positions 为 17 个服务顺序反馈（左6、右6、双夹爪角 rad、lift m、head pitch/yaw rad）；review(plan) 返回独立的证据字典。

- command 的精确键集合：home/sdk/joint_mode 仅 kind；home_exit 含 kind,side；lift 含 kind,meters；head 含 kind,degrees（pitch,yaw）；grip 含 kind,side,radians,accepted（两个值）；trajectory 含 kind,side,samples,period_s,grip_ranges（每臂一个上下界）。side 为 left/right/both。17 轴反馈由服务端复核，prepare 本身仅 list(source_positions)。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- status 录制健康且未锁；command 支持 home_exit/home/sdk/joint_mode/lift/head/grip/trajectory，lift meters∈[0,.78]、head degrees 两个值、grip radians∈[0,.80]、accepted 区间 [-.02,.87]；trajectory 2..2000 个 12 轴样本、period_s .025..05、活动轴余量 .03 rad、增量≤period×.30，闲置臂固定。
- review 返回当前 plan_sha256、wall（秒，issued≤wall≤当前且年龄≤3 s）、checks（含 identity,fresh_scene,stationary,health,isolation,estop_supervision,controller_generation,no_pending_targets,swept_volume,cables,payload，值全部 True），以及非空 geometry/health/clearance/controller 字典；服务端按类型另核验（例如 lift 需 empty_jaws）。

## 返回与退出条件

- 创建 15 s 有效 plan、evidence 和 review proof，通过 O_EXCL/O_NOFOLLOW、0600 写入三个目录；preflight 返回 receipt{id,kind,sha256,expires} 并核对摘要。prepare 不调用 run。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 录制/健康、命令形状、计划摘要、审核完整性、时间、字典、写文件或预检回执不符会失败；部分写入后失败可能留审核文件。

## 本次离线覆盖

- 合成 lift=.5 m 正常生成 3 个内存审核工件和 expires=115 的 receipt；lift=.79、空 checks、motion_locked 均拒绝，未提交 run。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 物理保护、真实独立审核、真实文件系统权限与服务端 preflight。

## 优点

- 真实客户端核查命令形状、证据摘要与时效，审核和下发分离。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。
- 合成审核内容是假数据，只证明客户端验证/转发结构。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-motion-guard/0.1.0/example.py
python -B -O skills/real/ex00165-motion-guard/0.1.0/example.py
```
