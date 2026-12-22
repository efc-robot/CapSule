# ex00165-sdk-release 0.1.0

[English](SKILL.en.md)

释放从未激活且空闲的 owner

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.release_unarmed`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- call(owner) 无额外参数，op=release。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- 原服务要求无 busy、motion.used=False、take=None、controller=None、无 fault，owner.checked() 通过且 observe 的模式为 UNSET。

## 返回与退出条件

- 服务返回 {'exiting':True}，置 release_requested 并记录 passive_client_exit；不表示物理停机。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 非空闲或已激活拒绝 not an idle never-armed session；模式已设 SDK mode set。

## 本次离线覆盖

- 合成录制中和已激活各拒绝；空闲未激活返回 exiting=true，核对 release/session。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 进程退出、现场模式/录制状态、物理停机。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-release/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-release/0.1.0/example.py
```
