# EX001 65 厂商 SDK 会话与观测 0.1.0

## 用途

包含单所有者会话、取图与状态回读、夹爪与轨迹反馈、录制和故障分类来源。

## 入口与依赖

入口：`skill.py:LeanRobot`。

Requires original vendor SDK, calibration.json, paired feedback dependencies and EX001 65 runtime.

## 验证与安全边界

Experimental hardware-facing source. Importing may depend on vendor modules and original host paths. This audit did not connect a robot or execute motion. Existing manufacturer protections and one-owner session rules must remain in force.

## 来源

EX001 65 vendor session and observation sources


设备身份已改为本地配置项，需按批准的平台现场设置。

设备身份使用本地配置标记；需要按获批平台设置后才能执行。

HTTP CLI 只允许回环监听（127.0.0.1、::1、localhost）。启动前设置强随机 CAPSULE_SDK_HTTP_TOKEN（至少 32 个 ASCII 字符），所有 HTTP 请求需要 Authorization: Bearer <token>。现场授权、厂商安全保护和独占会话仍须核验。
