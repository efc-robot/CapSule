# ex00165-sdk-result 0.1.0

[English](SKILL.en.md)

查询既有阶段回执结果

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.result`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- key：已有阶段 ID（服务校验名称格式），查询 op=result,id=key。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- 结果文件存在、非符号链接、同一 session；对断连后的请求只查询对应 ID。

## 返回与退出条件

- 返回服务保存的结果字典（outcome=pending/verified/blocked_or_uncertain，及 session、sha256/结果或原因等服务记录）。不传 run。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 未知 ID、旧 session 或不合法 ID 由服务拒绝；pending 不是最终结果。

## 本次离线覆盖

- 合成 pending 记录返回且 id/session 正确；unknown request 传播，无 run。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 实际结果文件持久性、完成/不确定结局、断连恢复。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-result/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-result/0.1.0/example.py
```
