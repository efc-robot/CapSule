# Find a Skill by goal · Capability

**Anyone can add an action category.** The categories below are a starting point. Propose a new goal and its first Skill or script in the same PR. [How to add a category](../CONTRIBUTING.en.md#add-capability)

[中文](capabilities.md) · [Library](README.en.md) · [All versions and dependencies](skill-versions.en.md) · [Scenes](scenes.en.md) · [Experience](experience.en.md)

Choose a goal, then an environment. Each link opens a versioned guide. Compare inputs, preconditions, outcomes and evidence before selecting a route. A Skill may serve several goals. Adjacent links are candidates, and the manifest records actual dependencies.

**Example** · For a simulated grasp, choose `sim-grasp-geometric` to specify a grasp point or approach. Choose `sim-pick-with-lift` when a successful lift is part of acceptance. Both require the original simulation context. Offline mock checks cover their interfaces.

| Goal | Related scripts |
| --- | --- |
| [Connections and devices](#runtime) | [Sources](infrastructure-assets.en.md#category-runtime) |
| [Perception and observation](#observe) | [Sources](infrastructure-assets.en.md#category-perception) |
| [Localization, calibration and alignment](#align) | [Sources](infrastructure-assets.en.md#category-calibration) |
| [Motion and planning](#motion) | [Sources](infrastructure-assets.en.md#category-motion) |
| [Grasping and holding](#grasp) | [Sources](infrastructure-assets.en.md#category-grasp) |
| [Transport and handover](#transfer) | [Sources](infrastructure-assets.en.md#category-motion) |
| [Placement and insertion](#place) | [Sources](infrastructure-assets.en.md#category-grasp) |
| [Pushing and sliding](#push) | [Sources](infrastructure-assets.en.md#category-motion) |
| [Pouring and flow control](#pour) | [Sources](infrastructure-assets.en.md#category-task) |
| [Verification, replay and recovery](#verify) | [Sources](infrastructure-assets.en.md#category-replay) |
| [Tasks and task stages](#task) | [Sources](infrastructure-assets.en.md#category-task) |

<a id="runtime"></a>

## Connections and devices

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Bind, inspect and release a session | real | [ex00165-sdk-session](../skills/real/ex00165-sdk-session/0.1.0/SKILL.en.md) L0 · [ex00165-sdk-status](../skills/real/ex00165-sdk-status/0.1.0/SKILL.en.md) L0 · [ex00165-sdk-release](../skills/real/ex00165-sdk-release/0.1.0/SKILL.en.md) L0 · [ex00165-vendor-sdk-service](../skills/real/ex00165-vendor-sdk-service/0.2.0/SKILL.en.md) L2 |
| Read state, submit reviewed actions and check receipts | real | [ex00165-sdk-read](../skills/real/ex00165-sdk-read/0.1.0/SKILL.en.md) L0 · [ex00165-sdk-run-reviewed](../skills/real/ex00165-sdk-run-reviewed/0.1.0/SKILL.en.md) L0 · [ex00165-sdk-result](../skills/real/ex00165-sdk-result/0.1.0/SKILL.en.md) L0 · [ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.en.md) L2 |

<a id="observe"></a>

## Perception and observation

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Scan a workbench and acquire snapshots or depth images | sim | [isaac-depth-image](../skills/sim/isaac-depth-image/0.1.0/SKILL.en.md) L0 |
| Scan a workbench and acquire snapshots or depth images | real | [ex00185-desktop-scan-toolkit](../skills/real/ex00185-desktop-scan-toolkit/0.2.0/SKILL.en.md) L2 · [ex00165-readback-observe](../skills/real/ex00165-readback-observe/0.1.0/SKILL.en.md) L0 · [ex00165-sdk-rgbd](../skills/real/ex00165-sdk-rgbd/0.1.0/SKILL.en.md) L0 |
| Measure edges, fuse wrist readings and observe contact | sim | [isaac-contact-observer](../skills/sim/isaac-contact-observer/0.1.0/SKILL.en.md) L0 |
| Measure edges, fuse wrist readings and observe contact | shared | [parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.en.md) L0 · [wrist-servo-reading-fusion](../skills/shared/wrist-servo-reading-fusion/0.1.0/SKILL.en.md) L0 |

<a id="align"></a>

## Localization, calibration and alignment

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Estimate pose from rays, surfaces or object geometry | sim | [bowls-wall-aligned-frame](../skills/sim/bowls-wall-aligned-frame/0.1.0/SKILL.en.md) L1 |
| Estimate pose from rays, surfaces or object geometry | real | [ex00185-wrist-observation](../skills/real/ex00185-wrist-observation/0.1.0/SKILL.en.md) L1 |
| Estimate pose from rays, surfaces or object geometry | shared | [ray-pose-estimation](../skills/shared/ray-pose-estimation/0.1.0/SKILL.en.md) L0 · [ex001-board-relative-height](../skills/shared/ex001-board-relative-height/0.1.0/SKILL.en.md) L1 |
| Compute pixel errors and assess recorded data | real | [ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.en.md) L1 · [ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.en.md) L1 |
| Compute pixel errors and assess recorded data | shared | [pixel-error](../skills/shared/pixel-error/1.0.0/SKILL.en.md) L0 |
| Choose a correction or run local alignment | real | [ex00165-align-worker](../skills/real/ex00165-align-worker/0.1.0/SKILL.en.md) L1 |
| Choose a correction or run local alignment | shared | [wrist-servo-decision](../skills/shared/wrist-servo-decision/0.1.0/SKILL.en.md) L1 |

<a id="motion"></a>

## Motion and planning

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Select joint solutions, plan and interpolate paths | sim | [tower-continuous-ik-choice](../skills/sim/tower-continuous-ik-choice/0.1.0/SKILL.en.md) L1 · [ex00165-kinematics-planning](../skills/sim/ex00165-kinematics-planning/0.1.0/SKILL.en.md) L1 |
| Select joint solutions, plan and interpolate paths | shared | [joint-angle-legal-representative](../skills/shared/joint-angle-legal-representative/0.1.0/SKILL.en.md) L0 · [trajectory-rrt-parameterize](../skills/shared/trajectory-rrt-parameterize/0.1.0/SKILL.en.md) L0 |
| Prepare, approach, move and withdraw | sim | [sim-arm-ready](../skills/sim/sim-arm-ready/0.1.0/SKILL.en.md) L1 · [sim-tcp-world-displacement](../skills/sim/sim-tcp-world-displacement/0.1.0/SKILL.en.md) L1 · [sim-make-room](../skills/sim/sim-make-room/0.1.0/SKILL.en.md) L1 · [tower-withdraw-after-release](../skills/sim/tower-withdraw-after-release/0.1.0/SKILL.en.md) L2 |
| Prepare, approach, move and withdraw | real | [ex00185-reviewed-approach](../skills/real/ex00185-reviewed-approach/0.1.0/SKILL.en.md) L2 |
| Coordinate feedback and review motion | sim | [tower-feedback-target](../skills/sim/tower-feedback-target/0.1.0/SKILL.en.md) L1 |
| Coordinate feedback and review motion | real | [ex00165-motion-guard](../skills/real/ex00165-motion-guard/0.1.0/SKILL.en.md) L0 · [ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.en.md) L2 |
| Coordinate feedback and review motion | shared | [ex001-paired-feedback-phase](../skills/shared/ex001-paired-feedback-phase/0.1.0/SKILL.en.md) L0 |

<a id="grasp"></a>

## Grasping and holding

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Open or close a gripper and inspect grip state | sim | [sim-open-gripper](../skills/sim/sim-open-gripper/0.1.0/SKILL.en.md) L0 · [sim-close-gripper](../skills/sim/sim-close-gripper/0.1.0/SKILL.en.md) L0 |
| Open or close a gripper and inspect grip state | real | [ex00165-gripper-feedback](../skills/real/ex00165-gripper-feedback/0.1.0/SKILL.en.md) L0 |
| Open or close a gripper and inspect grip state | shared | [tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.en.md) L1 |
| Choose grasp geometry or pick and verify lift | sim | [sim-grasp-geometric](../skills/sim/sim-grasp-geometric/0.1.0/SKILL.en.md) L1 · [sim-pick-with-lift](../skills/sim/sim-pick-with-lift/0.1.0/SKILL.en.md) L2 · [bowls-pregrasp-geometry](../skills/sim/bowls-pregrasp-geometry/0.1.0/SKILL.en.md) L1 · [mahjong-bonus-pickup](../skills/sim/mahjong-bonus-pickup/0.1.0/SKILL.en.md) L2 · [tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.en.md) L2 |
| Choose grasp geometry or pick and verify lift | shared | [parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.en.md) L0 |

<a id="transfer"></a>

## Transport and handover

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Order transfers, carry a held object or hand it over | sim | [bowls-transfer-order](../skills/sim/bowls-transfer-order/0.1.0/SKILL.en.md) L1 · [tower-carry-held-object](../skills/sim/tower-carry-held-object/0.1.0/SKILL.en.md) L2 · [sim-bimanual-handover](../skills/sim/sim-bimanual-handover/0.1.0/SKILL.en.md) L2 · [mahjong-bonus-handover](../skills/sim/mahjong-bonus-handover/0.1.0/SKILL.en.md) L2 · [robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.en.md) L2 |

<a id="place"></a>

## Placement and insertion

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Plan placement, place in a region or position a board | sim | [mahjong-target-placement-geometry](../skills/sim/mahjong-target-placement-geometry/0.1.0/SKILL.en.md) L1 · [mahjong-place-tile](../skills/sim/mahjong-place-tile/0.1.0/SKILL.en.md) L2 · [sim-place-held-in-region](../skills/sim/sim-place-held-in-region/0.1.0/SKILL.en.md) L2 · [robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.en.md) L2 · [tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.en.md) L2 · [tower-place-board-bimanual](../skills/sim/tower-place-board-bimanual/0.1.0/SKILL.en.md) L2 |
| Release supported objects and retreat | sim | [tower-runtime-support-release](../skills/sim/tower-runtime-support-release/0.1.0/SKILL.en.md) L2 · [sim-release-retreat](../skills/sim/sim-release-retreat/0.1.0/SKILL.en.md) L1 · [tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.en.md) L1 |
| Local error calculation and assessment for pen insertion | real | [ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.en.md) L1 · [ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.en.md) L1 |

<a id="push"></a>

## Pushing and sliding

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Push, slide to an edge, operate drawers or turn tiles | sim | [sim-push-object](../skills/sim/sim-push-object/0.1.0/SKILL.en.md) L1 · [sim-slide-to-table-edge](../skills/sim/sim-slide-to-table-edge/0.1.0/SKILL.en.md) L1 · [sim-braced-drawer](../skills/sim/sim-braced-drawer/0.1.0/SKILL.en.md) L2 · [mahjong-reveal-targets](../skills/sim/mahjong-reveal-targets/0.1.0/SKILL.en.md) L2 · [mahjong-topple-tile](../skills/sim/mahjong-topple-tile/0.1.0/SKILL.en.md) L1 |

<a id="pour"></a>

## Pouring and flow control

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Set targets, pace motion and sequence the pour | sim | [liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.en.md) L3 |
| Set targets, pace motion and sequence the pour | shared | [pour-target-geometry](../skills/shared/pour-target-geometry/0.1.0/SKILL.en.md) L1 · [slow-pour-pacing](../skills/shared/slow-pour-pacing/0.1.0/SKILL.en.md) L0 |
| Inspect simulation and hardware implementations | sim | [ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.en.md) L3 · [robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.en.md) L2 |
| Inspect simulation and hardware implementations | real | [ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.en.md) L3 |
| Classify particle regions and audit retention | sim | [particle-pour-region-classification](../skills/sim/particle-pour-region-classification/0.1.0/SKILL.en.md) L1 · [ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.en.md) L1 |

<a id="verify"></a>

## Verification, replay and recovery

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Check homing, observation timing and evidence | real | [ex001-post-home-controller-check](../skills/real/ex001-post-home-controller-check/0.1.0/SKILL.en.md) L1 · [ex00185-home-check](../skills/real/ex00185-home-check/0.1.0/SKILL.en.md) L1 · [ex00165-observation-clock-check](../skills/real/ex00165-observation-clock-check/0.1.0/SKILL.en.md) L1 |
| Check homing, observation timing and evidence | shared | [tower-evidence-packet-check](../skills/shared/tower-evidence-packet-check/0.1.0/SKILL.en.md) L1 |
| Check contact, support, clearance and release stability | sim | [tower-support-contact](../skills/sim/tower-support-contact/0.1.0/SKILL.en.md) L1 · [bowls-table-clearance](../skills/sim/bowls-table-clearance/0.1.0/SKILL.en.md) L1 · [tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.en.md) L1 |
| Check contact, support, clearance and release stability | shared | [tower-contact-veto](../skills/shared/tower-contact-veto/0.1.0/SKILL.en.md) L1 · [tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.en.md) L1 |
| Compare liquid state and sample boundaries | sim | [ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.en.md) L1 |
| Compare liquid state and sample boundaries | shared | [liquid-boundary-readback](../skills/shared/liquid-boundary-readback/0.1.0/SKILL.en.md) L0 · [liquid-state-audit](../skills/shared/liquid-state-audit/0.1.0/SKILL.en.md) L1 |
| Identify restart points, validate starts and replay | sim | [tower-entry-classification](../skills/sim/tower-entry-classification/0.1.0/SKILL.en.md) L1 · [toast-screened-start-check](../skills/sim/toast-screened-start-check/0.1.0/SKILL.en.md) L1 · [toast-screened-trajectory-replay](../skills/sim/toast-screened-trajectory-replay/0.1.0/SKILL.en.md) L2 · [ex001-tower-real2sim-replay](../skills/sim/ex001-tower-real2sim-replay/0.1.0/SKILL.en.md) L2 · [isaac-episode-state-replay](../skills/sim/isaac-episode-state-replay/0.1.0/SKILL.en.md) L2 |

<a id="task"></a>

## Tasks and task stages

| Goal | Environment | Skill guide and level |
| --- | --- | --- |
| Build towers, stack bowls, move bottles or place eggs | sim | [robodojo-tower](../skills/sim/robodojo-tower/0.1.0/SKILL.en.md) L3 · [tower-structure-strategy](../skills/sim/tower-structure-strategy/0.1.0/SKILL.en.md) L3 · [robodojo-bowls](../skills/sim/robodojo-bowls/0.1.0/SKILL.en.md) L3 · [robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.en.md) L2 · [robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.en.md) L2 |
| Fold clothing, prepare toast or replenish mahjong tiles | sim | [robodojo-fold](../skills/sim/robodojo-fold/0.1.0/SKILL.en.md) L3 · [robodojo-toast](../skills/sim/robodojo-toast/0.1.0/SKILL.en.md) L2 · [robodojo-mahjong](../skills/sim/robodojo-mahjong/0.1.0/SKILL.en.md) L3 · [mahjong-bonus-suffix](../skills/sim/mahjong-bonus-suffix/0.1.0/SKILL.en.md) L3 |
| Pour particles or liquids | sim | [ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.en.md) L3 · [robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.en.md) L2 · [liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.en.md) L3 |
| Pour particles or liquids | real | [ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.en.md) L3 |

For a missing capability, search [all source records](source-assets.en.md), [open issues](https://github.com/efc-robot/CapSule/issues) and [PRs](https://github.com/efc-robot/CapSule/pulls). Compare routes using the [contribution guide](../CONTRIBUTING.en.md). Agents can look up each environment and Skill ID in [catalog.json](catalog.json).
