# ex00165-sdk-rgbd 0.1.0

[English](SKILL.en.md)

读取同步多相机引用

`experimental` · `adapter-required` · `offline-mock-contract`

[清单](skill.yaml) · [入口](skill.py) · [归档源码](../../../../archive/source/65-real/sdk65_sol_client.py) (`SolClient.rgbd`) · [证据](evidence/validation.json)

## 输入与单位

- owner：已绑定的 SolClient（或同契约对象），其 _call 保留 session、调用本地主服务并返回 answer['result']；此包直接转发对应方法。
- call(owner) 无额外参数，op=rgbd；原服务采集 head、depth、left、right。

## 进入条件

- 现场必须有兼容且监督的本地唯一 owner 会话；客户端不建立厂商 SDK、自动重试或发心跳。
- owner.checked() 通过；相机源时间为秒，单帧接收时年龄 0..0.30 s，四流最大差≤0.10 s 且最旧距当前≤0.30 s。深度为 16 位 PNG，RGB 为 JPEG。

## 返回与退出条件

- 返回四流各自文件引用 path/sha256/bytes、stamp、received、frame、format、payload_start 与 skew_s，客户端不解码图像或进行坐标变换。

## 失败反馈

- 服务 answer['ok'] 为 false 时原客户端 Fault（RuntimeError），传输/字段错误传播；适配器本身不增加服务端检查。
- 未同步、过龄、坏 JPEG/深度 PNG、读接口异常由服务拒绝。

## 本次离线覆盖

- 合成四流引用及 skew_s=0，核对请求；模拟 unsynchronized RGB-D 拒绝。

## 未验证范围

- 真实 SDK、Unix socket、服务端实现及现场身份/记录/反馈/动作。
- 真实曝光同步、图像字节/深度值、相机标定和文件完整性。

## 优点

- 复用固定的 owner 方法与会话协议，未直接调用厂商 API。

## 局限性

- 离线示例使用哈希固定的真实归档客户端和内存传输 Stub；服务端拒绝由 Stub 返回，未运行实际 owner/SDK。

## 离线运行

从仓库根目录使用 Python 3.12，安装 requirements-dev.txt 与 requirements-compute.txt 后运行。示例仅使用合成输入或本地 Mock，并进行显式校验。

```sh
python -B skills/real/ex00165-sdk-rgbd/0.1.0/example.py
python -B -O skills/real/ex00165-sdk-rgbd/0.1.0/example.py
```
