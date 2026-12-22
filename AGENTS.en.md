# CapSule Agent Instructions

Chinese: [AGENTS.md](AGENTS.md).

CapSule is a public shared foundation for executable robot skills. Simulation and real-world implementations are recorded separately and linked through Scenes and Experience.

## Before editing

Read the [homepage](README.en.md), [Library](library/README.en.md), [usage and dependency guide](library/USAGE.en.md), [architecture](docs/ARCHITECTURE.en.md), and [contribution guide](CONTRIBUTING.en.md). Search the Library for existing technical routes and reusable versions before adding a Skill.

Use the [all-version index](library/skill-versions.en.md) or [usage-index.json](library/usage-index.json) for entries, manifests, guides, dependencies, and evidence. Search [all sources](library/source-assets.en.md), [infrastructure categories](library/infrastructure-assets.en.md), and [source-assets.json](library/source-assets.json) for scripts and historical implementations. Prepare declared dependencies, imports, original module context, and target-runtime adaptation. Acceptance follows recorded evidence.

## Asset rules

- Skills package reusable executable capabilities, including complete task scripts. Infrastructure scripts, experimental implementations, and historical sources remain discoverable through the source Library and can evolve into Skills around actual callable boundaries.
- L0–L4 describe packaging boundaries. Each task may use a different decomposition.
- Record environment, platform, inputs, preconditions, postconditions, failure output, coverage, strengths, limitations and evidence.
- Published versions are immutable. Create a new version and pin exact dependencies when modifying an existing route.
- Use distinct Skill IDs for distinct routes.
- Record simulation and real hardware evidence separately; mark unverified behavior clearly.

## Contribution sequence

Search, read the instructions, check the conditions, implement, validate, update documentation and submit a PR. Use a fork for independent research. Hardware execution requires site procedure and approved entrypoints.

Exclude credentials, private addresses, device identifiers, private raw logs and assets whose redistribution rights have not been established.

Validate manifests against `templates/skill.schema.json`; mark experimental versions source-only or adapter-required. Run offline, structural, unit and generator-consistency and navigation checks before submitting a PR.
