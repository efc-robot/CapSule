# Find a Skill by goal · Capability

[中文](capabilities.md) · [Propose a new action](../CONTRIBUTING.en.md#add-capability)

Match the success criterion first. Links show candidates, including experimental adapters. Check version evidence before use.

[Library](README.en.md) · [Scenes](scenes.en.md) · [Experience](experience.en.md) · [JSON](catalog.json)

| Domain | Sources |
| --- | --- |
| [Localization, calibration and alignment](#align) | [↗](infrastructure-assets.en.md#category-calibration) |
| [Grasping and holding](#grasp) | [↗](infrastructure-assets.en.md#category-grasp) |
| [Motion and planning](#motion) | [↗](infrastructure-assets.en.md#category-motion) |
| [Perception and observation](#observe) | [↗](infrastructure-assets.en.md#category-perception) |
| [Placement and insertion](#place) | [↗](infrastructure-assets.en.md#category-grasp) |
| [Pouring and flow control](#pour) | [↗](infrastructure-assets.en.md#category-task) |
| [Pushing and sliding](#push) | [↗](infrastructure-assets.en.md#category-motion) |
| [Connections and devices](#runtime) | [↗](infrastructure-assets.en.md#category-runtime) |
| [Tasks and task stages](#task) | [↗](infrastructure-assets.en.md#category-task) |
| [Transport and handover](#transfer) | [↗](infrastructure-assets.en.md#category-motion) |
| [Verification, replay and recovery](#verify) | [↗](infrastructure-assets.en.md#category-replay) |

<a id="align"></a>

## Localization, calibration and alignment

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Estimate local pose · estimate-pose | Return geometry in a specified frame | [real/ex00185-wrist-observation](../skills/real/ex00185-wrist-observation/0.1.0/SKILL.en.md) L1 · [shared/ex001-board-relative-height](../skills/shared/ex001-board-relative-height/0.1.0/SKILL.en.md) L1 · [shared/ray-pose-estimation](../skills/shared/ray-pose-estimation/0.1.0/SKILL.en.md) L0 · [sim/bowls-wall-aligned-frame](../skills/sim/bowls-wall-aligned-frame/0.1.0/SKILL.en.md) L1 |
| Image offset · image-error | Report target displacement in pixels | [shared/pixel-error](../skills/shared/pixel-error/1.0.0/SKILL.en.md) L0 · [real/ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.en.md) L1 · [real/ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.en.md) L1 |
| Visual alignment · center | Return correction or residual from observations | [real/ex00165-align-worker](../skills/real/ex00165-align-worker/0.1.0/SKILL.en.md) L1 · [shared/wrist-servo-decision](../skills/shared/wrist-servo-decision/0.1.0/SKILL.en.md) L1 |

<a id="grasp"></a>

## Grasping and holding

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Open gripper · open-gripper | Apply the requested opening | [sim/sim-open-gripper](../skills/sim/sim-open-gripper/0.1.0/SKILL.en.md) L0 |
| Close gripper · close-gripper | Complete the close command | [sim/sim-close-gripper](../skills/sim/sim-close-gripper/0.1.0/SKILL.en.md) L0 |
| Inspect grip · grip-check | Check aperture drift or grasp feedback | [real/ex00165-gripper-feedback](../skills/real/ex00165-gripper-feedback/0.1.0/SKILL.en.md) L0 · [shared/tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.en.md) L1 |
| Prepare grasp · pregrasp | Return edges or a candidate pose | [shared/parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.en.md) L0 · [sim/bowls-pregrasp-geometry](../skills/sim/bowls-pregrasp-geometry/0.1.0/SKILL.en.md) L1 |
| Grasp object · grasp-object | Establish a hold on the object | [sim/sim-grasp-geometric](../skills/sim/sim-grasp-geometric/0.1.0/SKILL.en.md) L1 |
| Pick with lift · pick | Verify object lift and retention | [sim/sim-pick-with-lift](../skills/sim/sim-pick-with-lift/0.1.0/SKILL.en.md) L2 · [sim/mahjong-bonus-pickup](../skills/sim/mahjong-bonus-pickup/0.1.0/SKILL.en.md) L2 |

Related · [sim/tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.en.md)

<a id="motion"></a>

## Motion and planning

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Select joint solution · choose-ik | Select a legal continuous solution | [shared/joint-angle-legal-representative](../skills/shared/joint-angle-legal-representative/0.1.0/SKILL.en.md) L0 · [sim/tower-continuous-ik-choice](../skills/sim/tower-continuous-ik-choice/0.1.0/SKILL.en.md) L1 |
| Plan trajectory · plan-path | Return a constrained candidate trajectory | [shared/trajectory-rrt-parameterize](../skills/shared/trajectory-rrt-parameterize/0.1.0/SKILL.en.md) L0 · [sim/ex00165-kinematics-planning](../skills/sim/ex00165-kinematics-planning/0.1.0/SKILL.en.md) L1 |
| Return to ready pose · ready | Idle arm reaches ready pose | [sim/sim-arm-ready](../skills/sim/sim-arm-ready/0.1.0/SKILL.en.md) L1 |
| Approach target · approach | Review approach path and receipt | [real/ex00185-reviewed-approach](../skills/real/ex00185-reviewed-approach/0.1.0/SKILL.en.md) L2 |
| Move tool · displace | Report displacement fraction | [sim/sim-tcp-world-displacement](../skills/sim/sim-tcp-world-displacement/0.1.0/SKILL.en.md) L1 |
| Make room · make-room | Meet clearance requirements | [sim/sim-make-room](../skills/sim/sim-make-room/0.1.0/SKILL.en.md) L1 |
| Withdraw · retreat | Clear the protected region | [sim/tower-withdraw-after-release](../skills/sim/tower-withdraw-after-release/0.1.0/SKILL.en.md) L2 · [sim/sim-release-retreat](../skills/sim/sim-release-retreat/0.1.0/SKILL.en.md) L1 |
| Update feedback · feedback | Return the next bounded target or phase | [shared/ex001-paired-feedback-phase](../skills/shared/ex001-paired-feedback-phase/0.1.0/SKILL.en.md) L0 · [sim/tower-feedback-target](../skills/sim/tower-feedback-target/0.1.0/SKILL.en.md) L1 · [real/ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.en.md) L2 |
| Review motion · review-motion | Accept or veto using independent evidence | [real/ex00165-motion-guard](../skills/real/ex00165-motion-guard/0.1.0/SKILL.en.md) L0 |

<a id="observe"></a>

## Perception and observation

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Capture observation · snapshot | Return a timestamped observation | [real/ex00165-readback-observe](../skills/real/ex00165-readback-observe/0.1.0/SKILL.en.md) L0 · [real/ex00165-sdk-rgbd](../skills/real/ex00165-sdk-rgbd/0.1.0/SKILL.en.md) L0 · [real/ex00185-desktop-scan-toolkit](../skills/real/ex00185-desktop-scan-toolkit/0.2.0/SKILL.en.md) L2 |
| Render depth · depth-preview | Produce a depth image | [sim/isaac-depth-image](../skills/sim/isaac-depth-image/0.1.0/SKILL.en.md) L0 |
| Measure edges · measure-edges | Locate both grip edges | [shared/parallel-grasp-edge-measure](../skills/shared/parallel-grasp-edge-measure/0.1.0/SKILL.en.md) L0 |
| Fuse wrist readings · fuse-wrist | Report measurement and disagreement | [shared/wrist-servo-reading-fusion](../skills/shared/wrist-servo-reading-fusion/0.1.0/SKILL.en.md) L0 |
| Observe contact · observe-contact | Summarize contact impulses | [sim/isaac-contact-observer](../skills/sim/isaac-contact-observer/0.1.0/SKILL.en.md) L0 |

<a id="place"></a>

## Placement and insertion

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Compute placement · placement-target | Return placement geometry | [sim/mahjong-target-placement-geometry](../skills/sim/mahjong-target-placement-geometry/0.1.0/SKILL.en.md) L1 · [sim/robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.en.md) L2 |
| Place object · place-object | Release stably in the target region | [sim/mahjong-place-tile](../skills/sim/mahjong-place-tile/0.1.0/SKILL.en.md) L2 · [sim/sim-place-held-in-region](../skills/sim/sim-place-held-in-region/0.1.0/SKILL.en.md) L2 · [sim/tower-pick-place-block](../skills/sim/tower-pick-place-block/0.1.0/SKILL.en.md) L2 · [sim/tower-place-board-bimanual](../skills/sim/tower-place-board-bimanual/0.1.0/SKILL.en.md) L2 |
| Release object · release | Release after checking support | [sim/tower-runtime-support-release](../skills/sim/tower-runtime-support-release/0.1.0/SKILL.en.md) L2 · [sim/sim-release-retreat](../skills/sim/sim-release-retreat/0.1.0/SKILL.en.md) L1 |

Related · [real/ex00185-offline-visual-servo-assessment](../skills/real/ex00185-offline-visual-servo-assessment/0.1.0/SKILL.en.md) · [real/ex00185-pen-label-error](../skills/real/ex00185-pen-label-error/0.1.0/SKILL.en.md) · [sim/tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.en.md)

<a id="pour"></a>

## Pouring and flow control

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Plan pouring pose · pour-target | Return vessel and tool targets | [shared/pour-target-geometry](../skills/shared/pour-target-geometry/0.1.0/SKILL.en.md) L1 |
| Pace pouring · pace-pour | Generate a paced sequence | [shared/slow-pour-pacing](../skills/shared/slow-pour-pacing/0.1.0/SKILL.en.md) L0 |
| Pour material · pour-material | Check retention under scene criteria | [sim/liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.en.md) L3 · [sim/ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.en.md) L3 · [sim/robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.en.md) L2 · [real/ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.en.md) L3 |
| Classify particles · count-particles | Check counts by region | [sim/particle-pour-region-classification](../skills/sim/particle-pour-region-classification/0.1.0/SKILL.en.md) L1 · [sim/ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.en.md) L1 |

<a id="push"></a>

## Pushing and sliding

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Push object · push-object | Move the object in the requested direction | [sim/sim-push-object](../skills/sim/sim-push-object/0.1.0/SKILL.en.md) L1 |
| Plan a push · plan-push | Return push direction and distance | [shared/ex001-orange-bottle-push](../skills/shared/ex001-orange-bottle-push/0.1.0/SKILL.en.md) L3 |
| Slide to edge · slide | Reach a graspable edge | [sim/sim-slide-to-table-edge](../skills/sim/sim-slide-to-table-edge/0.1.0/SKILL.en.md) L1 |
| Operate drawer · drawer | Reach target joint opening | [sim/sim-braced-drawer](../skills/sim/sim-braced-drawer/0.1.0/SKILL.en.md) L2 |
| Turn tiles · turn-tile | Reach target tile orientation | [sim/mahjong-reveal-targets](../skills/sim/mahjong-reveal-targets/0.1.0/SKILL.en.md) L2 · [sim/mahjong-topple-tile](../skills/sim/mahjong-topple-tile/0.1.0/SKILL.en.md) L1 |

<a id="runtime"></a>

## Connections and devices

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Bind session · bind-session | Bind the existing owner session | [real/ex00165-sdk-session](../skills/real/ex00165-sdk-session/0.1.0/SKILL.en.md) L0 · [real/ex00165-vendor-sdk-service](../skills/real/ex00165-vendor-sdk-service/0.2.0/SKILL.en.md) L2 |
| Release session · release-session | Confirm session release | [real/ex00165-sdk-release](../skills/real/ex00165-sdk-release/0.1.0/SKILL.en.md) L0 |
| Read device state · read-state | Return device or protection state | [real/ex00165-sdk-read](../skills/real/ex00165-sdk-read/0.1.0/SKILL.en.md) L0 · [real/ex00165-sdk-status](../skills/real/ex00165-sdk-status/0.1.0/SKILL.en.md) L0 |
| Submit reviewed command · reviewed-command | Return a single submission receipt | [real/ex00165-sdk-run-reviewed](../skills/real/ex00165-sdk-run-reviewed/0.1.0/SKILL.en.md) L0 · [real/ex00165-vendor-control-motion](../skills/real/ex00165-vendor-control-motion/0.2.0/SKILL.en.md) L2 |
| Check receipt · receipt | Resolve the command by ID | [real/ex00165-sdk-result](../skills/real/ex00165-sdk-result/0.1.0/SKILL.en.md) L0 |

<a id="task"></a>

## Tasks and task stages

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Build tower · build-tower | Check structure and supports | [sim/robodojo-tower](../skills/sim/robodojo-tower/0.1.0/SKILL.en.md) L3 · [sim/tower-structure-strategy](../skills/sim/tower-structure-strategy/0.1.0/SKILL.en.md) L3 |
| Stack bowls · stack-bowls | Check stack order and end state | [sim/robodojo-bowls](../skills/sim/robodojo-bowls/0.1.0/SKILL.en.md) L3 |
| Fold clothing · fold | Check folded state | [sim/robodojo-fold](../skills/sim/robodojo-fold/0.1.0/SKILL.en.md) L3 |
| Toast preparation · toast | Check task trajectory and final state | [sim/robodojo-toast](../skills/sim/robodojo-toast/0.1.0/SKILL.en.md) L2 |
| Replenish tiles · mahjong | Check final tile placement | [sim/robodojo-mahjong](../skills/sim/robodojo-mahjong/0.1.0/SKILL.en.md) L3 · [sim/mahjong-bonus-suffix](../skills/sim/mahjong-bonus-suffix/0.1.0/SKILL.en.md) L3 |
| Dispatch tabletop stages · tabletop-stage | Confirm simulation stages or preview and reconcile a hardware stage | [real/ex001-tabletop](../skills/real/ex001-tabletop/0.1.0/SKILL.en.md) L2 · [sim/ex001-tabletop](../skills/sim/ex001-tabletop/0.1.0/SKILL.en.md) L2 |

Related · [real/ex00185-particle-pour-baseline](../skills/real/ex00185-particle-pour-baseline/0.1.0/SKILL.en.md) · [sim/ex00185-desktop-pour-round5](../skills/sim/ex00185-desktop-pour-round5/0.5.0/SKILL.en.md) · [sim/liquid-observed-pour-sequence](../skills/sim/liquid-observed-pour-sequence/0.1.0/SKILL.en.md) · [sim/robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.en.md) · [sim/robodojo-egg](../skills/sim/robodojo-egg/0.1.0/SKILL.en.md) · [sim/robodojo-liquid](../skills/sim/robodojo-liquid/0.1.0/SKILL.en.md)

<a id="transfer"></a>

## Transport and handover

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Order transfers · order-transfer | Return an ordered target list | [sim/bowls-transfer-order](../skills/sim/bowls-transfer-order/0.1.0/SKILL.en.md) L1 |
| Carry held object · carry | Reach destination while holding | [sim/tower-carry-held-object](../skills/sim/tower-carry-held-object/0.1.0/SKILL.en.md) L2 · [sim/robodojo-bottles](../skills/sim/robodojo-bottles/0.1.0/SKILL.en.md) L2 |
| Bimanual handover · handover | Receiving arm holds the object | [sim/sim-bimanual-handover](../skills/sim/sim-bimanual-handover/0.1.0/SKILL.en.md) L2 · [sim/mahjong-bonus-handover](../skills/sim/mahjong-bonus-handover/0.1.0/SKILL.en.md) L2 |
| Plan a transfer · plan-transfer | Return ordered stages and target displacement | [shared/ex001-pink-cup-transfer](../skills/shared/ex001-pink-cup-transfer/0.1.0/SKILL.en.md) L3 · [shared/ex001-plush-carrot-transfer](../skills/shared/ex001-plush-carrot-transfer/0.1.0/SKILL.en.md) L3 · [shared/ex001-transfer](../skills/shared/ex001-transfer/0.1.0/SKILL.en.md) L2 |

<a id="verify"></a>

## Verification, replay and recovery

| Action | Acceptance | Candidate implementations |
| --- | --- | --- |
| Check home state · home-check | Return homing checks | [real/ex001-post-home-controller-check](../skills/real/ex001-post-home-controller-check/0.1.0/SKILL.en.md) L1 · [real/ex00185-home-check](../skills/real/ex00185-home-check/0.1.0/SKILL.en.md) L1 |
| Check freshness · check-freshness | Reject invalid or stale samples | [real/ex00165-observation-clock-check](../skills/real/ex00165-observation-clock-check/0.1.0/SKILL.en.md) L1 · [shared/tower-evidence-packet-check](../skills/shared/tower-evidence-packet-check/0.1.0/SKILL.en.md) L1 |
| Check support and clearance · support-check | Assess support or clearance constraints | [shared/tower-contact-veto](../skills/shared/tower-contact-veto/0.1.0/SKILL.en.md) L1 · [sim/bowls-table-clearance](../skills/sim/bowls-table-clearance/0.1.0/SKILL.en.md) L1 · [sim/tower-support-contact](../skills/sim/tower-support-contact/0.1.0/SKILL.en.md) L1 |
| Check stability · stability | Assess pose drift after release | [sim/tower-release-stability](../skills/sim/tower-release-stability/0.1.0/SKILL.en.md) L1 |
| Check liquid state · liquid-check | Check sample boundaries or state differences | [shared/liquid-boundary-readback](../skills/shared/liquid-boundary-readback/0.1.0/SKILL.en.md) L0 · [shared/liquid-state-audit](../skills/shared/liquid-state-audit/0.1.0/SKILL.en.md) L1 |
| Select restart · resume-check | Check state for a compatible restart | [sim/tower-entry-classification](../skills/sim/tower-entry-classification/0.1.0/SKILL.en.md) L1 · [sim/toast-screened-start-check](../skills/sim/toast-screened-start-check/0.1.0/SKILL.en.md) L1 |
| Replay · replay | Check playback against recorded states or paths | [sim/ex001-tower-real2sim-replay](../skills/sim/ex001-tower-real2sim-replay/0.1.0/SKILL.en.md) L2 · [sim/isaac-episode-state-replay](../skills/sim/isaac-episode-state-replay/0.1.0/SKILL.en.md) L2 · [sim/toast-screened-trajectory-replay](../skills/sim/toast-screened-trajectory-replay/0.1.0/SKILL.en.md) L2 |

Related · [shared/tower-grip-aperture-check](../skills/shared/tower-grip-aperture-check/0.1.0/SKILL.en.md) · [sim/ex00185-particle-pour-audit](../skills/sim/ex00185-particle-pour-audit/0.1.0/SKILL.en.md)

## Embodiments

- [ex001-dual-g@1.0.0](../embodiments/configurations/ex001-dual-g.yaml) · EX001 dual arm with G grippers

## Scene variants

- [pink-cup-desktop@1.0.0](../scenes/variants/pink-cup-desktop.yaml) · Inverted pink cup on workbench
- [plush-carrot-desktop@1.0.0](../scenes/variants/plush-carrot-desktop.yaml) · Plush carrot on workbench

## Evidence

- [tabletop-plans](../evidence/offline/tabletop-plans.yaml) · Ordered transfer steps and displacement matched the offline fixture. · shared/ex001-transfer@0.1.0 · passed · [↗](../tests/test_ex001_tabletop.py)
- [pink-cup-desktop](../evidence/real/pink-cup-desktop.yaml) · Stale video stopped the trial before motion. Transfer untested. · shared/ex001-pink-cup-transfer@0.1.0 · stopped · [↗](../experience/real2sim/ex001-tabletop-transfer.md)
- [plush-carrot-desktop](../evidence/real/plush-carrot-desktop.yaml) · In-place lift and return, then separate release and homing. Lateral transfer untested. · shared/ex001-plush-carrot-transfer@0.1.0 · partial · [↗](../experience/real2sim/ex001-tabletop-transfer.md)
