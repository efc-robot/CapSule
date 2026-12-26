# 按动作找能力 · Capability

[English](capabilities.en.md) · [每位贡献者都可以提出新动作](../CONTRIBUTING.md#add-capability)

先比较完成条件。闭爪、建立夹持、抓起并试抬各有判据。点击候选查看执行条件及验证范围。

[Library](README.md) · [Scenes](scenes.md) · [Experience](experience.md) · [JSON](catalog.json)

| 动作领域 | 基础设施源码 |
| --- | --- |
| [定位、标定与对中](#align) | [↗](infrastructure-assets.md#category-calibration) |
| [抓取与夹持](#grasp) | [↗](infrastructure-assets.md#category-grasp) |
| [运动与规划](#motion) | [↗](infrastructure-assets.md#category-motion) |
| [感知与观测](#observe) | [↗](infrastructure-assets.md#category-perception) |
| [放置与插入](#place) | [↗](infrastructure-assets.md#category-grasp) |
| [倾倒与控流](#pour) | [↗](infrastructure-assets.md#category-task) |
| [推动与滑动](#push) | [↗](infrastructure-assets.md#category-motion) |
| [连接与设备管理](#runtime) | [↗](infrastructure-assets.md#category-runtime) |
| [完整任务与任务阶段](#task) | [↗](infrastructure-assets.md#category-task) |
| [搬运与交接](#transfer) | [↗](infrastructure-assets.md#category-motion) |
| [验证、回放与恢复](#verify) | [↗](infrastructure-assets.md#category-replay) |

<a id="align"></a>

## 定位、标定与对中

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 估计局部位姿 · estimate-pose | 输出指定坐标系中的位置或姿态 | [real/ex00185-wrist-observation](../skills/real/ex00185-wrist-observation/0.1.0/SKILL.md) L1 · [shared/ex001-board-relative-height](../skills/shared/ex001-board-relative-height/0.1.0/SKILL.md) L1 · [shared/ray-pose-estimation](../skills/shared/ray-pose-estimation/0.1.0/SKILL.md) L0 · [sim/bowls-wall-aligned-frame](../skills/sim/bowls-wall-aligned-frame/0.1.0/SKILL.md) L1 |
| 像素误差 · image-error | 返回目标与参考点偏差 | [shared/pixel-error](../skills/shared/pixel-error/1.0.0/SKILL.md) L0 · [real/ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.md) L1 · [real/ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.md) L1 |
| 视觉对中 · center | 根据观测返回对中调整或残差 | [real/ex00165-align-worker](../skills/real/ex00165-align-worker/0.1.0/SKILL.md) L1 · [shared/wrist-servo-decision](../skills/shared/wrist-servo-decision/0.1.0/SKILL.md) L1 |

<a id="grasp"></a>

## 抓取与夹持

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 张爪 · open-gripper | 按给定开度执行张开 | [sim/sim-open-gripper](../skills/sim/sim-open-gripper/0.1.0/SKILL.md) L0 |
| 闭爪 · close-gripper | 完成闭合指令 | [sim/sim-close-gripper](../skills/sim/sim-close-gripper/0.1.0/SKILL.md) L0 |
| 检查夹持 · grip-check | 检查开度漂移或夹持反馈 | [real/ex00165-gripper-feedback](../skills/real/ex00165-gripper-feedback/0.1.0/SKILL.md) L0 · [shared/tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.md) L1 |
| 预抓定位 · pregrasp | 给出可用边缘或候选姿态 | [shared/parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.md) L0 · [sim/bowls-pregrasp-geometry](../skills/sim/bowls-pregrasp-geometry/0.1.0/SKILL.md) L1 |
| 抓取 · grasp-object | 目标建立有效夹持 | [sim/sim-grasp-geometric](../skills/sim/sim-grasp-geometric/0.1.0/SKILL.md) L1 |
| 抓起并试抬 · pick | 物体实际离开支撑面且夹持保持 | [sim/sim-pick-with-lift](../skills/sim/sim-pick-with-lift/0.1.0/SKILL.md) L2 · [sim/mahjong-bonus-pickup](../skills/sim/mahjong-bonus-pickup/0.1.0/SKILL.md) L2 |

相关步骤 · [sim/tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.md)

<a id="motion"></a>

## 运动与规划

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 关节解选择 · choose-ik | 选取合法连续关节值 | [shared/joint-angle-legal-representative](../skills/shared/joint-angle-legal-representative/0.1.0/SKILL.md) L0 · [sim/tower-continuous-ik-choice](../skills/sim/tower-continuous-ik-choice/0.1.0/SKILL.md) L1 |
| 轨迹规划 · plan-path | 返回符合约束的轨迹候选 | [shared/trajectory-rrt-parameterize](../skills/shared/trajectory-rrt-parameterize/0.1.0/SKILL.md) L0 · [sim/ex00165-kinematics-planning](../skills/sim/ex00165-kinematics-planning/0.1.0/SKILL.md) L1 |
| 回准备位 · ready | 空闲臂达到准备姿态 | [sim/sim-arm-ready](../skills/sim/sim-arm-ready/0.1.0/SKILL.md) L1 |
| 接近目标 · approach | 检查连续接近路径及回执 | [real/ex00185-reviewed-approach](../skills/real/ex00185-reviewed-approach/0.1.0/SKILL.md) L2 |
| 末端位移 · displace | 核对请求位移的完成比例 | [sim/sim-tcp-world-displacement](../skills/sim/sim-tcp-world-displacement/0.1.0/SKILL.md) L1 |
| 调整空间 · make-room | 目标可达空间满足约束 | [sim/sim-make-room](../skills/sim/sim-make-room/0.1.0/SKILL.md) L1 |
| 撤离 · retreat | 离开受保护区域 | [sim/tower-withdraw-after-release](../skills/sim/tower-withdraw-after-release/0.1.0/SKILL.md) L2 · [sim/sim-release-retreat](../skills/sim/sim-release-retreat/0.1.0/SKILL.md) L1 |
| 反馈控制 · feedback | 输出下一受限目标或阶段 | [shared/ex001-paired-feedback-phase](../skills/shared/ex001-paired-feedback-phase/0.1.0/SKILL.md) L0 · [sim/tower-feedback-target](../skills/sim/tower-feedback-target/0.1.0/SKILL.md) L1 · [real/ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.md) L2 |
| 动作审核 · review-motion | 按独立证据接受或拒绝 | [real/ex00165-motion-guard](../skills/real/ex00165-motion-guard/0.1.0/SKILL.md) L0 |

<a id="observe"></a>

## 感知与观测

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 同步观测 · snapshot | 取得带时间信息的观测 | [real/ex00165-readback-observe](../skills/real/ex00165-readback-observe/0.1.0/SKILL.md) L0 · [real/ex00165-sdk-rgbd](../skills/real/ex00165-sdk-rgbd/0.1.0/SKILL.md) L0 · [real/ex00185-desktop-scan-toolkit](../skills/real/ex00185-desktop-scan-toolkit/0.2.0/SKILL.md) L2 |
| 深度预览 · depth-preview | 输出深度预览图 | [sim/isaac-depth-image](../skills/sim/isaac-depth-image/0.1.0/SKILL.md) L0 |
| 边缘测量 · measure-edges | 返回夹持边缘对 | [shared/parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.md) L0 |
| 腕部融合 · fuse-wrist | 报告测量及分歧 | [shared/wrist-servo-reading-fusion](../skills/shared/wrist-servo-reading-fusion/0.1.0/SKILL.md) L0 |
| 观测接触 · observe-contact | 汇总接触冲量 | [sim/isaac-contact-observer](../skills/sim/isaac-contact-observer/0.1.0/SKILL.md) L0 |

<a id="place"></a>

## 放置与插入

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 放置定位 · placement-target | 返回放置目标几何 | [sim/mahjong-target-placement-geometry](../skills/sim/mahjong-target-placement-geometry/0.1.0/SKILL.md) L1 · [sim/robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.md) L2 |
| 放置物体 · place-object | 在目标区域稳定释放 | [sim/mahjong-place-tile](../skills/sim/mahjong-place-tile/0.1.0/SKILL.md) L2 · [sim/sim-place-held-in-region](../skills/sim/sim-place-held-in-region/0.1.0/SKILL.md) L2 · [sim/tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.md) L2 · [sim/tower-place-board-bimanual](../skills/sim/tower-place-board-bimanual/0.1.0/SKILL.md) L2 |
| 释放持物 · release | 确认支撑条件后解除夹持 | [sim/tower-runtime-support-release](../skills/sim/tower-runtime-support-release/0.1.0/SKILL.md) L2 · [sim/sim-release-retreat](../skills/sim/sim-release-retreat/0.1.0/SKILL.md) L1 |

相关步骤 · [real/ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.md) · [real/ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.md) · [sim/tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.md)

<a id="pour"></a>

## 倾倒与控流

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 倾倒定位 · pour-target | 返回瓶身与末端目标 | [shared/pour-target-geometry](../skills/shared/pour-target-geometry/0.1.0/SKILL.md) L1 |
| 控流节拍 · pace-pour | 生成受控分段序列 | [shared/slow-pour-pacing](../skills/shared/slow-pour-pacing/0.1.0/SKILL.md) L0 |
| 倾倒 · pour-material | 按场景判据核验目标容器留存 | [sim/liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.md) L3 · [sim/ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.md) L3 · [sim/robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.md) L2 · [real/ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.md) L3 |
| 颗粒分类与留存 · count-particles | 按区域核对粒子数 | [sim/particle-pour-region-classification](../skills/sim/particle-pour-region-classification/0.1.0/SKILL.md) L1 · [sim/ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.md) L1 |

<a id="push"></a>

## 推动与滑动

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 推动 · push-object | 目标按方向移动 | [sim/sim-push-object](../skills/sim/sim-push-object/0.1.0/SKILL.md) L1 |
| 生成推动计划 · plan-push | 返回推移方向和距离 | [shared/ex001-orange-bottle-push](../skills/shared/ex001-orange-bottle-push/0.1.0/SKILL.md) L3 |
| 滑至边缘 · slide | 目标移至可抓取边缘 | [sim/sim-slide-to-table-edge](../skills/sim/sim-slide-to-table-edge/0.1.0/SKILL.md) L1 |
| 抽屉操作 · drawer | 达到指定关节开度 | [sim/sim-braced-drawer](../skills/sim/sim-braced-drawer/0.1.0/SKILL.md) L2 |
| 翻牌 · turn-tile | 目标牌达到要求朝向 | [sim/mahjong-reveal-targets](../skills/sim/mahjong-reveal-targets/0.1.0/SKILL.md) L2 · [sim/mahjong-topple-tile](../skills/sim/mahjong-topple-tile/0.1.0/SKILL.md) L1 |

<a id="runtime"></a>

## 连接与设备管理

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 接入会话 · bind-session | 绑定唯一现有会话 | [real/ex00165-sdk-session](../skills/real/ex00165-sdk-session/0.1.0/SKILL.md) L0 · [real/ex00165-vendor-sdk-service](../skills/real/ex00165-vendor-sdk-service/0.2.0/SKILL.md) L2 |
| 释放会话 · release-session | 确认会话已释放 | [real/ex00165-sdk-release](../skills/real/ex00165-sdk-release/0.1.0/SKILL.md) L0 |
| 查询设备状态 · read-state | 取得当前状态或保护回读 | [real/ex00165-sdk-read](../skills/real/ex00165-sdk-read/0.1.0/SKILL.md) L0 · [real/ex00165-sdk-status](../skills/real/ex00165-sdk-status/0.1.0/SKILL.md) L0 |
| 审核后提交 · reviewed-command | 返回单次提交回执 | [real/ex00165-sdk-run-reviewed](../skills/real/ex00165-sdk-run-reviewed/0.1.0/SKILL.md) L0 · [real/ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.md) L2 |
| 查询回执 · receipt | 按编号取得命令状态 | [real/ex00165-sdk-result](../skills/real/ex00165-sdk-result/0.1.0/SKILL.md) L0 |

<a id="task"></a>

## 完整任务与任务阶段

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 搭塔 · build-tower | 按任务判据核对结构和支撑 | [sim/robodojo-tower](../skills/sim/robodojo-tower/0.1.0/SKILL.md) L3 · [sim/tower-structure-strategy](../skills/sim/tower-structure-strategy/0.1.0/SKILL.md) L3 |
| 叠碗 · stack-bowls | 核对叠放次序与终态 | [sim/robodojo-bowls](../skills/sim/robodojo-bowls/0.1.0/SKILL.md) L3 |
| 叠衣 · fold | 核对衣物折叠终态 | [sim/robodojo-fold](../skills/sim/robodojo-fold/0.1.0/SKILL.md) L3 |
| 烤吐司 · toast | 核对原任务轨迹与终态 | [sim/robodojo-toast](../skills/sim/robodojo-toast/0.1.0/SKILL.md) L2 |
| 麻将补牌 · mahjong | 核对补牌落位 | [sim/robodojo-mahjong](../skills/sim/robodojo-mahjong/0.1.0/SKILL.md) L3 · [sim/mahjong-bonus-suffix](../skills/sim/mahjong-bonus-suffix/0.1.0/SKILL.md) L3 |
| 桌面任务调度 · tabletop-stage | 仿真逐阶段确认，真机预览或查询单步回执 | [real/ex001-tabletop](../skills/real/ex001-tabletop/0.1.0/SKILL.md) L2 · [sim/ex001-tabletop](../skills/sim/ex001-tabletop/0.1.0/SKILL.md) L2 |

相关步骤 · [real/ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.md) · [sim/ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.md) · [sim/liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.md) · [sim/robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.md) · [sim/robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.md) · [sim/robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.md)

<a id="transfer"></a>

## 搬运与交接

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 搬运排序 · order-transfer | 返回目标移运顺序 | [sim/bowls-transfer-order](../skills/sim/bowls-transfer-order/0.1.0/SKILL.md) L1 |
| 持物搬运 · carry | 保持夹持到达目标区 | [sim/tower-carry-held-object](../skills/sim/tower-carry-held-object/0.1.0/SKILL.md) L2 · [sim/robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.md) L2 |
| 双臂交接 · handover | 接收臂稳定持物 | [sim/sim-bimanual-handover](../skills/sim/sim-bimanual-handover/0.1.0/SKILL.md) L2 · [sim/mahjong-bonus-handover](../skills/sim/mahjong-bonus-handover/0.1.0/SKILL.md) L2 |
| 生成抓放计划 · plan-transfer | 返回含目标和顺序的抓放计划 | [shared/ex001-pink-cup-transfer](../skills/shared/ex001-pink-cup-transfer/0.1.0/SKILL.md) L3 · [shared/ex001-plush-carrot-transfer](../skills/shared/ex001-plush-carrot-transfer/0.1.0/SKILL.md) L3 · [shared/ex001-transfer](../skills/shared/ex001-transfer/0.1.0/SKILL.md) L2 |

<a id="verify"></a>

## 验证、回放与恢复

| 动作 | 完成条件 | 候选实现 |
| --- | --- | --- |
| 归位检查 · home-check | 返回归位状态检查结果 | [real/ex001-post-home-controller-check](../skills/real/ex001-post-home-controller-check/0.1.0/SKILL.md) L1 · [real/ex00185-home-check](../skills/real/ex00185-home-check/0.1.0/SKILL.md) L1 |
| 时序核验 · check-freshness | 拒绝无效或过期采样 | [real/ex00165-observation-clock-check](../skills/real/ex00165-observation-clock-check/0.1.0/SKILL.md) L1 · [shared/tower-evidence-packet-check](../skills/shared/tower-evidence-packet-check/0.1.0/SKILL.md) L1 |
| 接触与净空核验 · support-check | 判断支撑或间隙约束 | [shared/tower-contact-veto](../skills/shared/tower-contact-veto/0.1.0/SKILL.md) L1 · [sim/bowls-table-clearance](../skills/sim/bowls-table-clearance/0.1.0/SKILL.md) L1 · [sim/tower-support-contact](../skills/sim/tower-support-contact/0.1.0/SKILL.md) L1 |
| 释放稳定性 · stability | 判断释放后的姿态漂移 | [sim/tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.md) L1 |
| 流体状态核验 · liquid-check | 核对采样边界或状态差异 | [shared/liquid-boundary-readback](../skills/shared/liquid-boundary-readback/0.1.0/SKILL.md) L0 · [shared/liquid-state-audit](../skills/shared/liquid-state-audit/0.1.0/SKILL.md) L1 |
| 接续入口判断 · resume-check | 核对状态并判断可接续点 | [sim/tower-entry-classification](../skills/sim/tower-entry-classification/0.1.0/SKILL.md) L1 · [sim/toast-screened-start-check](../skills/sim/toast-screened-start-check/0.1.0/SKILL.md) L1 |
| 回放 · replay | 按指定状态或轨迹核验回放 | [sim/ex001-tower-real2sim-replay](../skills/sim/ex001-tower-real2sim-replay/0.1.0/SKILL.md) L2 · [sim/isaac-episode-state-replay](../skills/sim/isaac-episode-state-replay/0.1.0/SKILL.md) L2 · [sim/toast-screened-trajectory-replay](../skills/sim/toast-screened-trajectory-replay/0.1.0/SKILL.md) L2 |

相关步骤 · [shared/tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.md) · [sim/ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.md)

## 机器人本体

- [ex001-dual-g@1.0.0](../embodiments/configurations/ex001-dual-g.yaml) · EX001 双臂与 G 型夹爪

## 场景变体

- [pink-cup-desktop@1.0.0](../scenes/variants/pink-cup-desktop.yaml) · 倒置粉杯桌面场景
- [plush-carrot-desktop@1.0.0](../scenes/variants/plush-carrot-desktop.yaml) · 连体毛绒萝卜桌面场景

## 追加证据

- [tabletop-plans](../evidence/offline/tabletop-plans.yaml) · 共享搬运计划的步骤与目标位移通过离线比较。 · shared/ex001-transfer@0.1.0 · passed · [↗](../tests/test_ex001_tabletop.py)
- [pink-cup-desktop](../evidence/real/pink-cup-desktop.yaml) · 画面超时保护在运动前停止，搬运待验证。 · shared/ex001-pink-cup-transfer@0.1.0 · stopped · [↗](../experience/real2sim/ex001-tabletop-transfer.md)
- [plush-carrot-desktop](../evidence/real/plush-carrot-desktop.yaml) · 原地抬放后另行松爪归位，横移未执行。 · shared/ex001-plush-carrot-transfer@0.1.0 · partial · [↗](../experience/real2sim/ex001-tabletop-transfer.md)
