# ex00165-sdk-run-reviewed 0.1.0

[English](SKILL.en.md)

提交已审核的阶段回执

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.run`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- receipt 字典含 id、sha256（来自 prepare/preflight）；转发 op=run,id=receipt['id'],sha256=receipt['sha256'],session。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- 服务端要求同一 session、未出现过结果文件、审核计划有效且摘要匹配、现场状态仍合规；只提交一次。

## 返回与退出条件

- 服务端首先保存 pending、启动单工作线程后返回 {id,accepted:true,verified:false}；调用者随后查询 result，不依据 accepted 判定动作结果。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 缺回执字段 KeyError；已有提交、摘要不符或过期审查拒绝。断连后重连查询 result，不重发。

## 本次离线覆盖

- 合成 receipt 返回 accepted=true, verified=false；显式第二次请求得到 Stub 的 already submitted 拒绝，确认无隐式重试。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 真实 worker、审核摘要、计划执行、断连恢复或实际结果。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-run-reviewed/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-run-reviewed/0.1.0/example.py
```
