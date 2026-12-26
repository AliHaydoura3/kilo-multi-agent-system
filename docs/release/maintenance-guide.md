# Maintenance Guide

## Keeping the system current

- Review `.kilo/agents/`, `.kilo/skills/`, and `.kilo/rules/` when Kilo releases a new version.
- Confirm agent permission blocks remain least-privilege.
- Confirm skill frontmatter (`name`, `description`) remains valid.
- Confirm rule files remain consistent with governance docs.
- Update `kilo.jsonc` only with officially supported keys.

## Versioning

- Track changes to agent definitions, skills, rules, and governance docs in Git.
- Record breaking changes to agent contracts in CHANGELOG.md.
- Do not invent a release history.

## Free-only policy

- Preserve the free-only requirement: no paid providers, subscriptions, or credits.
- Review any new dependency or integration for cost before adding.
