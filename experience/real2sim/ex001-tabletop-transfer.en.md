# EX001 tabletop policy transfer

[中文](ex001-tabletop-transfer.md)

## What the field trials covered

Head RGB-D localized the object and wrist images provided contact checks. Recheck the task-to-base transform on site. The two records describe related field trials. Their digests identify local source notes. Neither establishes end-to-end hardware success for this release.

**Plush carrot.** The first lift moved the tool while the toy stayed on the table. After regrasping the thicker body, the operator requested an in-place lift with constant aperture. Fresh observations and pose checks preceded lowering after a recording interruption. Release and homing followed separately. Check the object as well as the tool. Lateral transfer remains untested. [Field summary](../../evidence/real/plush-carrot-desktop.yaml)

**Inverted pink cup.** Stale video during recording stopped the run before motion. Test read-only streaming and recording separately, then check timestamps and session health. [Stop record](../../evidence/real/pink-cup-desktop.yaml)

## Task plans

Pass orange-bottle-push (−Y 80 mm), pink-cup-transfer or plush-carrot-transfer (+Y 65 mm) to the [simulation](../../skills/sim/ex001-tabletop/0.1.0/SKILL.md) or [hardware](../../skills/real/ex001-tabletop/0.1.0/SKILL.md) entry point. Both load the same right-arm plan. The cup and carrot share the transfer sequence.

Preview one stage with the bound SDK owner, calibrated site planner and independent review. Never copy simulated finger angles to hardware. Use the existing motion guard and reconcile a lost receipt with lookup by saved ID. Never resubmit automatically. Check the object before advancing. Offline tests cover plans and interface contracts only. Hardware transfer remains unverified.
