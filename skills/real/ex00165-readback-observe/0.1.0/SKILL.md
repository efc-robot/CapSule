# ex00165-readback-observe 0.1.0

[English](SKILL.en.md)

读取当前会话状态反馈

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.observe`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- 调用 call(owner)，无额外参数。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- 原 owner.checked() 核验会话代次、身份、录制健康；反馈包含必需的有限关节值。

## 返回与退出条件

- owner 返回 received_s（接收墙钟秒）、positions（左/右各6 joint、两个 arm_gripper rad、lift_joint m，共15）、sdk_reported_mode 字符串、source_timestamp_verified=False。服务端在未配置控制器时可报告 UNSET。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 原 owner 遇反馈异常锁存故障；客户端只传播拒绝。

## 本次离线覆盖

- 合成 15 个位置、lift=.5、UNSET、source_timestamp_verified=false，验证 observe/session 请求；模拟 invalid feedback 拒绝。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 实际采样时间和独立编码器/TF 对齐。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-readback-observe/0.1.0/example.py
python -B -O skills/real/ex00165-readback-observe/0.1.0/example.py
```
