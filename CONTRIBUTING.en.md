# Contributing to CapSule

Chinese: [CONTRIBUTING.md](CONTRIBUTING.md).

CapSule accepts contributions through forks and pull requests reviewed by designated maintainers.

## What if a similar Skill exists?

| Principle | Contributor and reviewer action |
| --- | --- |
| Reuse first | Search [capabilities by goal](library/capabilities.en.md), [sources](library/source-assets.en.md), [scenes](library/scenes.en.md), [experience](library/experience.en.md), [issues](https://github.com/efc-robot/CapSule/issues) and [PRs](https://github.com/efc-robot/CapSule/pulls). Reuse a match and contribute replication evidence separately. |
| Allow alternatives | Give an independent method a new ID. Explain the objects, sensors, strengths, limits and conditions that favor each route. |
| Extract common Skills | Compare inputs, outputs, units, initial and final states, and failure handling. Share compatible steps and pin the versions actually called. |
| Keep versions immutable | Publish improvements as new versions and preserve prior packages. Append replication results as Evidence linked to the tested version and Scene. Record lessons and interpretation in Experience. |
| Recommend based on evidence | Maintainers compare scenes, criteria and evidence. Keep candidates side by side when evidence is limited. Distinguish offline, simulation and hardware results. |

New Skills and versions must fill out the [relationship section](.github/PULL_REQUEST_TEMPLATE.md). Reviewers compare inputs, success criteria, methods and evidence. CI lists related implementations for review.

## Explain the value to the next task

Give one concrete example of what an existing implementation handled, what your change solved and where others could use it. For replication alone, provide the original version, scene, criterion and result.

> Both the pink cup and plush carrot tasks call `shared/ex001-transfer@0.1.0` to generate an eight-stage transfer plan. Each task supplies object parameters. For a similar object, start with that sequence and check supported types, grasp offsets and site adapters. Existing evidence covers offline plans. Lateral transfer still needs hardware verification.

<a id="add-capability"></a>

## Adding an action type

Anyone can propose an action with its first Skill or source example. Search aliases, open PRs and related scripts first. Reuse an action if its parameters express the same success criterion. For example, a new vision method for grasping can use `grasp-object`. A target torque can justify a distinct fastening criterion.

Edit the bilingual YAML under `capabilities/` with the closest action, difference and example in your PR. For an existing action only declare `capabilities` in the new Skill. Use an external pin for a version change. Run `python -B scripts/check_generated.py --write` and include the generated diff. [Rules and templates](docs/REGISTRY.en.md)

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
