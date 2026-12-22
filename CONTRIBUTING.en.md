# Contributing to CapSule

Chinese: [CONTRIBUTING.md](CONTRIBUTING.md).

CapSule accepts contributions through forks and pull requests reviewed by designated maintainers.

## Skills and versions

Every executable contribution is a Skill, from primitives and local skills to composition and full task scripts. Tasks may mix L0–L4 levels. Create a new version for changes within the same technical route; use separate Skill IDs for distinct routes. Preserve previously published versions and record the source version.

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
3. Add or update a versioned Skill, Scene or Experience.
4. Run offline checks and regenerate the Library.
5. Open a pull request to the main repository.
6. Designated maintainers review and merge it.

Independent studies and long-running experiments can use forks. Formal Library entries follow the above rules.
