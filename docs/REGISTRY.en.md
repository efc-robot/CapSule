# CapSule v0.2 · Asset registration and discovery

[中文](REGISTRY.md) · [Find an action](../library/capabilities.en.md) · [Contribute](../CONTRIBUTING.en.md)

## From task to candidate

Run these read-only Python 3.12 commands at the repository root. They return JSON and use the standard library. Source search also needs the Git LFS payload for `library/source-assets.json`.

```bash
python capsule.py search "pick up" --env sim
python capsule.py search --capability pick --execution adapter-required
python capsule.py search "plan-transfer" --embodiment ex001-dual-g --level L3
python capsule.py search wrist --include-source --limit 10 --offset 0
python capsule.py search --kind variants
python capsule.py search pink-cup --kind observations
python capsule.py inspect shared/ex001-pink-cup-transfer@0.1.0
python capsule.py tree real/ex001-tabletop
python capsule.py doctor real/ex001-tabletop
python capsule.py doctor
```

Search IDs, bilingual names, aliases and descriptions. Other views include domains, scenes, embodiments and experience. Sources participate only without platform, level or embodiment filters. Environment selection is exact. Check shared plans as well as hardware implementations. Hardware filtering checks declared platform and available arm count. Confirm sensors, control modes, frames, dependencies, calibration and live state separately. Doctor reports missing files, module clues and adapter prerequisites. Dynamic imports and services require checks in the target environment.

Use `environment/id@version` to resolve an exact version. Omit the version to use the selected default. Specify the environment for ambiguous IDs. The dependency tree includes alternatives selected at runtime. Inspect returns observations for that exact version and the current implementation's action groups.

## What to contribute

| Change | Editable source | Rule |
| --- | --- | --- |
| Alternative method | [Skill template](../templates/skill.yaml) | Declare `capabilities: [grasp-object]` in a new package. Distinct approaches get separate IDs. Preserve old versions. |
| New term or outcome | [Domain example](../capabilities/grasp.yaml) | Add synonyms to aliases. Anyone may propose a domain or action with a unique ID, bilingual names and success criteria, and a working reference or source example. |
| Version selection | [Recommendation](../registry/recommendations/real/ex00165-vendor-sdk-service.yaml) | Store skill, version and reason in `registry/recommendations/<environment>/<id>.yaml`. Select explicitly for multiple versions. Roll back by changing this file. Dependencies stay pinned. |
| Robot, gripper or sensors | [Configuration](../embodiments/configurations/ex001-dual-g.yaml) | Reference components by ID@version. Reuse identical configurations. Keep calibration and credentials local. |
| Object or layout | [Scene variant](../scenes/variants/pink-cup-desktop.yaml) | Pin a base Scene and configuration. Record objects, initial state, frame, target and calibration requirements. |
| Reproduction, failure or stop | [Offline evidence](../evidence/offline/tabletop-plans.yaml) · [Field summary](../evidence/real/pink-cup-desktop.yaml) | Append a separate YAML file with the exact Skill, criterion, outcome, intervention and source. Pin a configuration and variant for simulation and hardware. |
| Interpretation | [Tabletop experience](../experience/real2sim/ex001-tabletop-transfer.en.md) | Explain goal changes, observations and transfer limits. |

Add actions to `capabilities/<domain>.yaml`. Each domain has id, zh, en, owner and a source_category matching an infrastructure category. Legacy mappings use the action's skills list of environment/ID pairs. New packages declare their actions in the manifest. A source-only example can use sources. Replace the illustrative reference below with a real entry.

```yaml
- id: tighten-to-torque
  zh: 按扭矩旋紧
  en: Tighten to target torque
  aliases: [定扭锁紧]
  success_zh: 实测扭矩落入任务容差
  success_en: Measured torque is within task tolerance
  skills: [sim/example-tightening]
```

Add new files for revised configurations and variants. Store evidence under `evidence/{offline,sim,real}/` with result passed, partial, failed or stopped. For a scope matching the directory, source_sha256 identifies the public artifact bytes. Use field-observation only for contextual hardware notes. That digest identifies the local source report, while artifact links to the public summary. Appending observations leaves promotion and version selection to reviewers.

## Maintainers

Install [development dependencies](../library/USAGE.en.md) and run the following against an updated main reference.

```bash
python -B scripts/check_generated.py --write
python -B scripts/check_generated.py
python -B scripts/verify_capsule.py
python -B scripts/check_navigation.py
python -B -m unittest discover -s tests -v
python -B scripts/check_contribution.py origin/main
```

Include generated changes with the PR. Resolve source conflicts first, then rebuild the bilingual guides and website index. CI checks historical files against the base, detects conflicting aliases, missing references and dependency cycles, and reports same-action candidates. Maintainers review semantics, comparable evidence and added value.
