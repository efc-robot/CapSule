---
id: ex001-tabletop-transfer
status: partial
title: EX001 tabletop policy transfer
title_zh: EX001 桌面策略从仿真到真机
license: CC-BY-NC-4.0
skills: [shared/ex001-orange-bottle-push@0.1.0, shared/ex001-pink-cup-transfer@0.1.0, shared/ex001-plush-carrot-transfer@0.1.0, shared/ex001-transfer@0.1.0, sim/ex001-tabletop@0.1.0, real/ex001-tabletop@0.1.0]
scenes: [ex00185-desktop-workbench]
evidence: ../../skills/real/ex001-tabletop/0.1.0/evidence/validation.json
---
# EX001 桌面策略从仿真到真机

[English](ex001-tabletop-transfer.en.md)

编排 Agent 选取下表中的任务，交给[仿真入口](../../skills/sim/ex001-tabletop/0.1.0/SKILL.md)或[真机入口](../../skills/real/ex001-tabletop/0.1.0/SKILL.md)。两端读取同一版任务计划。杯子和胡萝卜共用[搬运步骤](../../skills/shared/ex001-transfer/0.1.0/SKILL.md)。

| 任务 | 右臂目标 |
| --- | --- |
| [orange-bottle-push](../../skills/shared/ex001-orange-bottle-push/0.1.0/SKILL.md) | 橙瓶保持直立，沿 −Y 推 80 mm |
| [pink-cup-transfer](../../skills/shared/ex001-pink-cup-transfer/0.1.0/SKILL.md) | 粉杯沿 +Y 搬运 65 mm |
| [plush-carrot-transfer](../../skills/shared/ex001-plush-carrot-transfer/0.1.0/SKILL.md) | 毛绒胡萝卜沿 +Y 搬运 65 mm |

在仓库根目录使用现场已绑定的 owner、规划器和独立审核材料预览单步。

```python
from runpy import run_path

entry = run_path("skills/real/ex001-tabletop/0.1.0/skill.py")
preview_stage = entry["call"]
lookup = entry["lookup"]
preview = preview_stage("pink-cup-transfer", owner, planner, review=review)
```

现场规划器负责将目标转换为标定后的动作，禁止照搬仿真夹爪角度。所有提交沿用原有 SDK 会话和运动审核。回执丢失时按已保存的编号调用 `lookup(owner, receipt_id)`，禁止自动重发。命令成功后还需观测物体再决定下一步。

离线测试只验证计划和调用流程。尚未验证真机迁移效果。

## 现场记录与计划的差异

两个历史试验都使用头部 RGB-D 定位，腕部图像辅助检查局部接触。执行前要在现场确认任务坐标和基座坐标的变换。仿真的夹爪角度只供仿真使用。

**毛绒萝卜**是连体玩具。首次试抬时末端升高，物体仍在桌上。重新选择较厚的抓点后，任务改为保持开度、原地抬放。录像中断后重新核对姿态和新观测，完成下放，随后单独松爪归位。判断试抬要核对物体离桌和夹持状态。计划中的横移仍待测。[现场摘要](../../evidence/real/plush-carrot-desktop.yaml)

**倒置粉杯**在录制期间触发画面时效保护，运动前停止。只读取流与同步录制需要分别复测，检查相机时间戳、录像和会话后再判断能否开始。该记录只覆盖一次受阻试跑。[停止记录](../../evidence/real/pink-cup-desktop.yaml)

现场摘要中的摘要值对应本地原始实验说明。公开版只保留脱敏结论，两个现场试验均未确认发布包端到端执行成功。
