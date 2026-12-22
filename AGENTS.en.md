# CapSule Agent Instructions

Chinese: [AGENTS.md](AGENTS.md).

CapSule is a public shared foundation for executable robot skills. Simulation and real-world implementations are recorded separately and linked through Scenes and Experience.

## Before editing

Read the project entry guide, Library, architecture and contribution guide. Search the Library for existing technical routes and reusable versions before adding a Skill.

## Asset rules

- Every executable contribution, including a complete task script, is a Skill.
- L0–L4 describe packaging boundaries. Each task may use a different decomposition.
- Record environment, platform, inputs, preconditions, postconditions, failure output, coverage, strengths, limitations and evidence.
- Published versions are immutable. Create a new version and pin exact dependencies when modifying an existing route.
- Use distinct Skill IDs for distinct routes.
- Record simulation and real hardware evidence separately; mark unverified behavior clearly.

## Contribution sequence

Search, read the instructions, check the conditions, implement, validate, update documentation and submit a PR. Use a fork for independent research. Hardware execution requires site procedure and approved entrypoints.

Exclude credentials, private addresses, device identifiers, private raw logs and assets whose redistribution rights have not been established.

Validate manifests against `templates/skill.schema.json`; mark experimental versions source-only or adapter-required. Run offline, structural, unit and generator-consistency checks before submitting a PR.
