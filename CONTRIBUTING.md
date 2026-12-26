# Contributing

Thank you for contributing to the Kilo Multi-Agent System.

## How to contribute

1. Inspect the repository structure, [AGENTS.md](https://github.com/AliHaydoura3/kilo-multi-agent-system/blob/main/AGENTS.md), and governance docs before making changes.
2. Preserve existing work; do not overwrite useful content without justification.
3. Follow the engineering standards in [docs/governance/engineering-standards.md](https://github.com/AliHaydoura3/kilo-multi-agent-system/blob/main/docs/governance/engineering-standards.md).
4. Do not invent requirements, architecture, stack, or domain details.
5. Report assumptions and uncertainty.
6. Do not make unapproved scope changes.
7. Do not commit secrets, credentials, or personal data.
8. Use only free tools, models, and services; no paid dependencies.
9. Obtain human approval for scope, architecture, security-sensitive, destructive, merge, or release changes.

## Agent and skill changes

- New agents go under `.kilo/agents/` with valid Kilo frontmatter.
- New skills go under `.kilo/skills/<name>/SKILL.md` with `name` and `description` frontmatter.
- New rules go under `.kilo/rules/` and must be referenced in `kilo.jsonc` `instructions`.

## License

MIT License. Copyright (c) 2026 Ali Haydoura.
