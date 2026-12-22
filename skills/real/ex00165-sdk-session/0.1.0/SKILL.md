# ex00165-sdk-session 0.1.0

[English](SKILL.en.md)

绑定已有单 owner 会话

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient`) · [证据](evidence/validation.json)

## 输入与单位

- call(runtime_dir,*,source_root,expected_serial)：已有私有运行时目录（含 sdk.sock）、包含 sdk65_sol_client.py 和其依赖的 source_root、本地预期设备标识字符串。

## 进入条件

- expected_serial 非空且非 CONFIGURE_ 前缀；source_root 存在，客户端公开 SHA-256 与清单一致，模块 SERIAL 等于 expected_serial，status mode=owner、state.serial 匹配、motor_api=True。需要匹配本地校准和已有服务。

## 返回与退出条件

- 构建并返回 SolClient，保存 root、session、generation；构造只调用 status，不建立厂商 SDK。后续 status 核对 session/generation。

## 失败反馈

- 配置 ValueError、摘要 ValueError、身份 RuntimeError、服务 Fault 或文件/导入/传输异常；公开归档标识为占位且缺实际 calibration.json，现场需独立配置。

## 本次离线覆盖

- 使用真实客户端与 Stub 导入配置/传输：绑定 synthetic-session、generation [1,2]；占位标识、错误标识、no reply 被拒绝，身份拒绝无请求。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 现场受控配置、真实源绑定和实际校准、owner 进程生命周期。

## 优点

- 绑定时哈希检查及身份检查，避免创建重复 SDK 连接。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。
- 示例仅替换运行时身份和缺失校准的合成配置；未在本地创建 socket。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-session/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-session/0.1.0/example.py
```
