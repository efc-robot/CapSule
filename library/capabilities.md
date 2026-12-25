# 按动作找能力 · Capability

**每位贡献者都可以新增动作类型。** 下面的分类是起点。发现新的动作目标时，可以把分类和首个 Skill 或脚本一起提 PR。[如何新增动作类型](../CONTRIBUTING.md#add-capability)

[English](capabilities.en.md) · [Library](README.md) · [全部版本与依赖](skill-versions.md) · [场景](scenes.md) · [经验](experience.md)

先选动作，再选环境。点 Skill 名进入版本说明，比较输入、前置状态、完成条件和证据。同一个 Skill 可以出现在多个动作下。并列链接供筛选，实际调用关系以清单为准。

**例子** · 在仿真里抓物体，需要指定抓点或接近方向时看 `sim-grasp-geometric`，要求抬起来才算成功时看 `sim-pick-with-lift`。两者都依赖原仿真上下文，离线模拟测试覆盖接口。

| 想完成的动作 | 相关脚本 |
| --- | --- |
| [连接与设备管理](#runtime) | [查源码](infrastructure-assets.md#category-runtime) |
| [感知与观测](#observe) | [查源码](infrastructure-assets.md#category-perception) |
| [定位、标定与对中](#align) | [查源码](infrastructure-assets.md#category-calibration) |
| [运动与规划](#motion) | [查源码](infrastructure-assets.md#category-motion) |
| [抓取与夹持](#grasp) | [查源码](infrastructure-assets.md#category-grasp) |
| [搬运与交接](#transfer) | [查源码](infrastructure-assets.md#category-motion) |
| [放置与插入](#place) | [查源码](infrastructure-assets.md#category-grasp) |
| [推动与滑动](#push) | [查源码](infrastructure-assets.md#category-motion) |
| [倾倒与控流](#pour) | [查源码](infrastructure-assets.md#category-task) |
| [验证、回放与恢复](#verify) | [查源码](infrastructure-assets.md#category-replay) |
| [完整任务与任务阶段](#task) | [查源码](infrastructure-assets.md#category-task) |

<a id="runtime"></a>

## 连接与设备管理

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 接入、查询与释放会话 | real | [ex00165-sdk-session](../skills/real/ex00165-sdk-session/0.1.0/SKILL.md) L0 · [ex00165-sdk-status](../skills/real/ex00165-sdk-status/0.1.0/SKILL.md) L0 · [ex00165-sdk-release](../skills/real/ex00165-sdk-release/0.1.0/SKILL.md) L0 · [ex00165-vendor-sdk-service](../skills/real/ex00165-vendor-sdk-service/0.2.0/SKILL.md) L2 |
| 回读状态、提交已审核动作与查询回执 | real | [ex00165-sdk-read](../skills/real/ex00165-sdk-read/0.1.0/SKILL.md) L0 · [ex00165-sdk-run-reviewed](../skills/real/ex00165-sdk-run-reviewed/0.1.0/SKILL.md) L0 · [ex00165-sdk-result](../skills/real/ex00165-sdk-result/0.1.0/SKILL.md) L0 · [ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.md) L2 |

<a id="observe"></a>

## 感知与观测

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 扫描桌面、读取快照与深度图 | sim | [isaac-depth-image](../skills/sim/isaac-depth-image/0.1.0/SKILL.md) L0 |
| 扫描桌面、读取快照与深度图 | real | [ex00185-desktop-scan-toolkit](../skills/real/ex00185-desktop-scan-toolkit/0.2.0/SKILL.md) L2 · [ex00165-readback-observe](../skills/real/ex00165-readback-observe/0.1.0/SKILL.md) L0 · [ex00165-sdk-rgbd](../skills/real/ex00165-sdk-rgbd/0.1.0/SKILL.md) L0 |
| 测量边缘、融合腕部读数与观测接触 | sim | [isaac-contact-observer](../skills/sim/isaac-contact-observer/0.1.0/SKILL.md) L0 |
| 测量边缘、融合腕部读数与观测接触 | shared | [parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.md) L0 · [wrist-servo-reading-fusion](../skills/shared/wrist-servo-reading-fusion/0.1.0/SKILL.md) L0 |

<a id="align"></a>

## 定位、标定与对中

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 从射线、平面或物体几何估计位姿 | sim | [bowls-wall-aligned-frame](../skills/sim/bowls-wall-aligned-frame/0.1.0/SKILL.md) L1 |
| 从射线、平面或物体几何估计位姿 | real | [ex00185-wrist-observation](../skills/real/ex00185-wrist-observation/0.1.0/SKILL.md) L1 |
| 从射线、平面或物体几何估计位姿 | shared | [ray-pose-estimation](../skills/shared/ray-pose-estimation/0.1.0/SKILL.md) L0 · [ex001-board-relative-height](../skills/shared/ex001-board-relative-height/0.1.0/SKILL.md) L1 |
| 计算像素误差与离线评估 | real | [ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.md) L1 · [ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.md) L1 |
| 计算像素误差与离线评估 | shared | [pixel-error](../skills/shared/pixel-error/1.0.0/SKILL.md) L0 |
| 选择对中动作与执行局部对齐 | real | [ex00165-align-worker](../skills/real/ex00165-align-worker/0.1.0/SKILL.md) L1 |
| 选择对中动作与执行局部对齐 | shared | [wrist-servo-decision](../skills/shared/wrist-servo-decision/0.1.0/SKILL.md) L1 |

<a id="motion"></a>

## 运动与规划

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 选择关节解、规划与插值轨迹 | sim | [tower-continuous-ik-choice](../skills/sim/tower-continuous-ik-choice/0.1.0/SKILL.md) L1 · [ex00165-kinematics-planning](../skills/sim/ex00165-kinematics-planning/0.1.0/SKILL.md) L1 |
| 选择关节解、规划与插值轨迹 | shared | [joint-angle-legal-representative](../skills/shared/joint-angle-legal-representative/0.1.0/SKILL.md) L0 · [trajectory-rrt-parameterize](../skills/shared/trajectory-rrt-parameterize/0.1.0/SKILL.md) L0 |
| 准备、接近、移动与撤离 | sim | [sim-arm-ready](../skills/sim/sim-arm-ready/0.1.0/SKILL.md) L1 · [sim-tcp-world-displacement](../skills/sim/sim-tcp-world-displacement/0.1.0/SKILL.md) L1 · [sim-make-room](../skills/sim/sim-make-room/0.1.0/SKILL.md) L1 · [tower-withdraw-after-release](../skills/sim/tower-withdraw-after-release/0.1.0/SKILL.md) L2 |
| 准备、接近、移动与撤离 | real | [ex00185-reviewed-approach](../skills/real/ex00185-reviewed-approach/0.1.0/SKILL.md) L2 |
| 双臂反馈与动作审核 | sim | [tower-feedback-target](../skills/sim/tower-feedback-target/0.1.0/SKILL.md) L1 |
| 双臂反馈与动作审核 | real | [ex00165-motion-guard](../skills/real/ex00165-motion-guard/0.1.0/SKILL.md) L0 · [ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.md) L2 |
| 双臂反馈与动作审核 | shared | [ex001-paired-feedback-phase](../skills/shared/ex001-paired-feedback-phase/0.1.0/SKILL.md) L0 |

<a id="grasp"></a>

## 抓取与夹持

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 开合夹爪与回读夹持状态 | sim | [sim-open-gripper](../skills/sim/sim-open-gripper/0.1.0/SKILL.md) L0 · [sim-close-gripper](../skills/sim/sim-close-gripper/0.1.0/SKILL.md) L0 |
| 开合夹爪与回读夹持状态 | real | [ex00165-gripper-feedback](../skills/real/ex00165-gripper-feedback/0.1.0/SKILL.md) L0 |
| 开合夹爪与回读夹持状态 | shared | [tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.md) L1 |
| 选择抓点或完成拾取与试抬 | sim | [sim-grasp-geometric](../skills/sim/sim-grasp-geometric/0.1.0/SKILL.md) L1 · [sim-pick-with-lift](../skills/sim/sim-pick-with-lift/0.1.0/SKILL.md) L2 · [bowls-pregrasp-geometry](../skills/sim/bowls-pregrasp-geometry/0.1.0/SKILL.md) L1 · [mahjong-bonus-pickup](../skills/sim/mahjong-bonus-pickup/0.1.0/SKILL.md) L2 · [tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.md) L2 |
| 选择抓点或完成拾取与试抬 | shared | [parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.md) L0 |

<a id="transfer"></a>

## 搬运与交接

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 安排移运顺序、搬运持物或双臂交接 | sim | [bowls-transfer-order](../skills/sim/bowls-transfer-order/0.1.0/SKILL.md) L1 · [tower-carry-held-object](../skills/sim/tower-carry-held-object/0.1.0/SKILL.md) L2 · [sim-bimanual-handover](../skills/sim/sim-bimanual-handover/0.1.0/SKILL.md) L2 · [mahjong-bonus-handover](../skills/sim/mahjong-bonus-handover/0.1.0/SKILL.md) L2 · [robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.md) L2 |

<a id="place"></a>

## 放置与插入

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 计划落点、区域放置与双臂放板 | sim | [mahjong-target-placement-geometry](../skills/sim/mahjong-target-placement-geometry/0.1.0/SKILL.md) L1 · [mahjong-place-tile](../skills/sim/mahjong-place-tile/0.1.0/SKILL.md) L2 · [sim-place-held-in-region](../skills/sim/sim-place-held-in-region/0.1.0/SKILL.md) L2 · [robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.md) L2 · [tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.md) L2 · [tower-place-board-bimanual](../skills/sim/tower-place-board-bimanual/0.1.0/SKILL.md) L2 |
| 支撑释放与松爪撤离 | sim | [tower-runtime-support-release](../skills/sim/tower-runtime-support-release/0.1.0/SKILL.md) L2 · [sim-release-retreat](../skills/sim/sim-release-retreat/0.1.0/SKILL.md) L1 · [tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.md) L1 |
| 笔入筒相关的局部误差计算与评估 | real | [ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.md) L1 · [ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.md) L1 |

<a id="push"></a>

## 推动与滑动

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 直推、滑至桌边、开抽屉与翻牌 | sim | [sim-push-object](../skills/sim/sim-push-object/0.1.0/SKILL.md) L1 · [sim-slide-to-table-edge](../skills/sim/sim-slide-to-table-edge/0.1.0/SKILL.md) L1 · [sim-braced-drawer](../skills/sim/sim-braced-drawer/0.1.0/SKILL.md) L2 · [mahjong-reveal-targets](../skills/sim/mahjong-reveal-targets/0.1.0/SKILL.md) L2 · [mahjong-topple-tile](../skills/sim/mahjong-topple-tile/0.1.0/SKILL.md) L1 |

<a id="pour"></a>

## 倾倒与控流

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 计算倾倒目标、控制节奏与分段执行 | sim | [liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.md) L3 |
| 计算倾倒目标、控制节奏与分段执行 | shared | [pour-target-geometry](../skills/shared/pour-target-geometry/0.1.0/SKILL.md) L1 · [slow-pour-pacing](../skills/shared/slow-pour-pacing/0.1.0/SKILL.md) L0 |
| 查找仿真与真机倾倒实现 | sim | [ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.md) L3 · [robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.md) L2 |
| 查找仿真与真机倾倒实现 | real | [ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.md) L3 |
| 划分颗粒区域与核验留存 | sim | [particle-pour-region-classification](../skills/sim/particle-pour-region-classification/0.1.0/SKILL.md) L1 · [ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.md) L1 |

<a id="verify"></a>

## 验证、回放与恢复

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 检查归位、观测时间与证据一致性 | real | [ex001-post-home-controller-check](../skills/real/ex001-post-home-controller-check/0.1.0/SKILL.md) L1 · [ex00185-home-check](../skills/real/ex00185-home-check/0.1.0/SKILL.md) L1 · [ex00165-observation-clock-check](../skills/real/ex00165-observation-clock-check/0.1.0/SKILL.md) L1 |
| 检查归位、观测时间与证据一致性 | shared | [tower-evidence-packet-check](../skills/shared/tower-evidence-packet-check/0.1.0/SKILL.md) L1 |
| 检查接触、支撑、净空和释放稳定性 | sim | [tower-support-contact](../skills/sim/tower-support-contact/0.1.0/SKILL.md) L1 · [bowls-table-clearance](../skills/sim/bowls-table-clearance/0.1.0/SKILL.md) L1 · [tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.md) L1 |
| 检查接触、支撑、净空和释放稳定性 | shared | [tower-contact-veto](../skills/shared/tower-contact-veto/0.1.0/SKILL.md) L1 · [tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.md) L1 |
| 核对液体状态与采样边界 | sim | [ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.md) L1 |
| 核对液体状态与采样边界 | shared | [liquid-boundary-readback](../skills/shared/liquid-boundary-readback/0.1.0/SKILL.md) L0 · [liquid-state-audit](../skills/shared/liquid-state-audit/0.1.0/SKILL.md) L1 |
| 选择接续点、核对起点与回放 | sim | [tower-entry-classification](../skills/sim/tower-entry-classification/0.1.0/SKILL.md) L1 · [toast-screened-start-check](../skills/sim/toast-screened-start-check/0.1.0/SKILL.md) L1 · [toast-screened-trajectory-replay](../skills/sim/toast-screened-trajectory-replay/0.1.0/SKILL.md) L2 · [ex001-tower-real2sim-replay](../skills/sim/ex001-tower-real2sim-replay/0.1.0/SKILL.md) L2 · [isaac-episode-state-replay](../skills/sim/isaac-episode-state-replay/0.1.0/SKILL.md) L2 |

<a id="task"></a>

## 完整任务与任务阶段

| 子目标 | 环境 | Skill 说明与层级 |
| --- | --- | --- |
| 搭塔、叠碗、搬瓶与放蛋 | sim | [robodojo-tower](../skills/sim/robodojo-tower/0.1.0/SKILL.md) L3 · [tower-structure-strategy](../skills/sim/tower-structure-strategy/0.1.0/SKILL.md) L3 · [robodojo-bowls](../skills/sim/robodojo-bowls/0.1.0/SKILL.md) L3 · [robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.md) L2 · [robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.md) L2 |
| 叠衣、吐司与麻将补牌 | sim | [robodojo-fold](../skills/sim/robodojo-fold/0.1.0/SKILL.md) L3 · [robodojo-toast](../skills/sim/robodojo-toast/0.1.0/SKILL.md) L2 · [robodojo-mahjong](../skills/sim/robodojo-mahjong/0.1.0/SKILL.md) L3 · [mahjong-bonus-suffix](../skills/sim/mahjong-bonus-suffix/0.1.0/SKILL.md) L3 |
| 颗粒与液体倾倒 | sim | [ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.md) L3 · [robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.md) L2 · [liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.md) L3 |
| 颗粒与液体倾倒 | real | [ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.md) L3 |

找不到合适的实现时，继续查[全部源码](source-assets.md)、[在研 Issue](https://github.com/efc-robot/CapSule/issues) 和 [PR](https://github.com/efc-robot/CapSule/pulls)。按[贡献规范](../CONTRIBUTING.md)比较路线。Agent 可用环境和 Skill ID 在 [catalog.json](catalog.json) 中查版本和证据。
