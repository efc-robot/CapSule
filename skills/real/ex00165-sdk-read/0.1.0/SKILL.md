# ex00165-sdk-read 0.1.0

[English](SKILL.en.md)

读取已注册 SDK 接口

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.read`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- method：service.name 字符串，如 state.get_all_joint_states；单位和返回数据由选定接口定义。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- 服务端 registry 中 method 必须存在且 route=read，owner.checked() 通过；原调用超时 1.5 s。

## 返回与退出条件

- 转发 op=read,method,session。普通结果 received（接收秒）与 data；较大 JSON 或 protobuf 返回 encoding、path、sha256、bytes；相机返回文件引用和 stamp/received/frame/format/payload_start（深度 PNG 偏移）。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 服务端拒绝未安装/非 read 接口；相机过龄或格式不符也失败。

## 本次离线覆盖

- 合成 state.get_all_joint_states 得 lift_joint=.5，检查 method/session；模拟 homing 被拒绝。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 真实读 API registry、各接口载荷及 blob 文件。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-read/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-read/0.1.0/example.py
```
