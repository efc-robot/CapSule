# CapSule Agent Instructions

Chinese: [AGENTS.md](AGENTS.md).

CapSule is a public shared foundation for executable robot skills. Simulation and real-world implementations are recorded separately and linked through Scenes and Experience.

## Before editing

Start with [capabilities by goal](library/capabilities.en.md). Look up candidates by environment and ID in [catalog.json](library/catalog.json). Compare inputs, hardware, state and acceptance criteria. Check sources, scenes, experience, [open issues](https://github.com/efc-robot/CapSule/issues) and [PRs](https://github.com/efc-robot/CapSule/pulls). Record exact candidate versions, reuse, gaps and rationale. Mark unavailable sources as unchecked.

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

Contributors may extend the action categories. When a goal and its acceptance criteria need a new category, [follow the guide](CONTRIBUTING.en.md#add-capability) to update the bilingual domain definition, link a real example and explain the boundary in the same PR.

Version an existing route and give an independent approach its own ID. Check interfaces, units and state before sharing a common subskill. For new Skills and versions, complete “Relationship to existing capabilities” in the [PR template](.github/PULL_REQUEST_TEMPLATE.md) and declare capabilities in the new manifest. Support recommendation changes with comparable scenes and evidence.

Search, read the instructions, check the conditions, implement, validate, update documentation and submit a PR. Use a fork for independent research. Hardware execution requires site procedure and approved entrypoints.

Exclude credentials, private addresses, device identifiers, private raw logs and assets whose redistribution rights have not been established.

Validate manifests against `templates/skill.schema.json`; mark experimental versions source-only or adapter-required. Run offline, structural, unit and generator-consistency and navigation checks before submitting a PR.

Read [registry rules](docs/REGISTRY.en.md). Search via `python capsule.py search`. Maintain YAML inputs and regenerate with `python -B scripts/check_generated.py --write`. Append evidence and change recommendations outside published packages.
