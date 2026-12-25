# Contributing to CapSule

Chinese: [CONTRIBUTING.md](CONTRIBUTING.md).

CapSule accepts contributions through forks and pull requests reviewed by designated maintainers.

## What if a similar Skill exists?

| Principle | Contributor and reviewer action |
| --- | --- |
| Reuse first | Search [capabilities by goal](library/capabilities.en.md), [sources](library/source-assets.en.md), [scenes](library/scenes.en.md), [experience](library/experience.en.md), [issues](https://github.com/efc-robot/CapSule/issues) and [PRs](https://github.com/efc-robot/CapSule/pulls). Reuse a match and contribute replication evidence separately. |
| Allow alternatives | Give an independent method a new ID. Explain the objects, sensors, strengths, limits and conditions that favor each route. |
| Extract common Skills | Compare inputs, outputs, units, initial and final states, and failure handling. Share compatible steps and pin the versions actually called. |
| Keep versions immutable | Publish improvements to the same route as new versions. Preserve prior packages. Add new validation records as Experience linked to the tested version and Scene. |
| Recommend based on evidence | Maintainers compare scenes, criteria and evidence. Keep candidates side by side when evidence is limited. Distinguish offline, simulation and hardware results. |

For new Skills and versions, **complete the required relationship section** in the [PR template](.github/PULL_REQUEST_TEMPLATE.md). Update the [English](library/capabilities.en.md) and [Chinese](library/capabilities.md) guides with the goal, environment, level and versioned guide link. Maintainers review overlap and added value and request missing comparisons.

<a id="add-capability"></a>

## Adding an action category

Any contributor may propose a new category alongside its first example or group existing assets in a PR. Maintainers review it through the usual process. No advance reservation is needed.

1. **Compare goals and acceptance criteria.** Geometric and visual grasps both belong under Grasping. Tightening to a target torque could warrant Turning and fastening (illustrative ID `turn`). Add a row under an existing category for a finer step.
2. **Update both guides.** Add a table entry and a corresponding section in [English](library/capabilities.en.md) and [Chinese](library/capabilities.md). Copy a nearby section and use the same unique lowercase English anchor in both files, such as `<a id="turn"></a>` linked by `#turn`. Include both names, scope and success criteria. Preserve existing anchors.
3. **Link an example.** Include a versioned Skill guide, environment and level, or link a specific [archived script](library/source-assets.en.md) and describe the required adaptation. Open an issue for a request without an implementation. A Skill may serve several categories.
4. **Explain the difference.** Compare the closest category and cite evidence in the PR. Maintainers check synonyms, anchors and links in both languages. The two Markdown guides define these groups and can reference existing Skill versions directly.

## Skills and infrastructure scripts

Skills range from primitives to task scripts and can mix L0–L4 levels. When a parent Skill calls pixel error computation, for example, pin `shared/pixel-error@1.0.0` in `skill_dependencies`. Scripts tied to their original context may enter the infrastructure index. Document purpose, provenance, dependencies, adaptation conditions and why packaging is pending.

## Version directory

```text
<skill-id>/
├── README.md
└── <version>/
    ├── skill.py
    ├── skill.yaml
    ├── SKILL.md
    ├── SKILL.en.md
    ├── example.py
    └── evidence/validation.json
```

Use [the manifest template](templates/skill.yaml). Provide ID, version, level, environment, status, execution status, entrypoint, bilingual descriptions, platforms, inputs, preconditions, postconditions, dependencies, exact Skill dependencies, sources, license, coverage, strengths, limitations and evidence. Experimental source snapshots may have incomplete detailed examples; mark source-only or adapter-required and state the verified structural scope. Attach tests or reproducible commands for offline behavior and changes to verified routes. Hardware evidence can link to reviewed resources instead of embedding raw recordings.

## Pull request checklist

- [ ] Search the Library and reuse compatible assets.
- [ ] Use the correct Skill ID and version.
- [ ] State execution conditions, input/output contracts, dependencies, coverage, limitations and evidence.
- [ ] Provide an example or command for the declared runtime.
- [ ] Keep simulation and real-world evidence separate.
- [ ] Exclude credentials, private addresses and device identities.
- [ ] Update the Library and link Scenes or Experience.
- [ ] Preserve earlier versions.
- [ ] Regenerate the three indexes in the order documented in the [usage guide](library/USAGE.en.md), then run offline, contract, unit, generation consistency and navigation checks.

## Fork workflow

1. Fork the CapSule repository.
2. Create a research branch.
3. Group related Skills, infrastructure scripts, Scenes or Experience around one goal.
4. Run offline checks and regenerate the Library.
5. Open a pull request to the main repository.
6. Designated maintainers review and merge it.

Independent studies and long-running experiments can use forks. Formal Library entries follow the above rules.
