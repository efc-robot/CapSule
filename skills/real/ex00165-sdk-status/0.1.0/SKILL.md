# ex00165-sdk-status 0.1.0

[English](SKILL.en.md)

查询绑定会话及代次

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.status`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- call(owner) 无额外参数；status 不附 session 字段。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- SolClient 已保存 session/generation，status 的两字段必须完全相等。

## 返回与退出条件

- 返回服务状态字典：mode,session,state,elapsed_s,motor_api,active_request,requested_work,motion_locked,generation；state 依空闲/忙状态包含录制、故障、身份、控制状态等。elapsed_s 为服务运行秒。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- session 或 generation 改变则 stale client，不能自动重新绑定或解释为健康。

## 本次离线覆盖

- 模拟 mode owner、generation [1,2]、motor_api=true；status 不含 session，代次改变后真实客户端拒绝 stale client。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 真实代次变化、状态完整性、服务健康及设备状态。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-status/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-status/0.1.0/example.py
```
