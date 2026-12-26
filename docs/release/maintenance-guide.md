# Maintenance Guide

## Keeping the system current

Review the following when you update agents, skills, rules, commands, or when Kilo releases a new version:

### Agents (`.kilo/agents/`)

- Confirm each agent definition has valid Kilo frontmatter (`description`, `mode`, `permission`).
- Confirm `mode` is one of `primary`, `subagent`, or `all`.
- Confirm permission blocks follow least privilege (no unrestricted bash, no wildcard edit allow unless justified).
- Confirm the Code Reviewer has no edit allow permissions.
- Confirm delegation targets in `task` permissions reference existing agent files.
- Confirm referenced skills in `skill` permissions exist under `.kilo/skills/`.

### Skills (`.kilo/skills/<name>/SKILL.md`)

- Confirm each `SKILL.md` has `name` and `description` frontmatter.
- Confirm the skill directory name matches the frontmatter `name`.
- Confirm no duplicate skill names.

### Rules (`.kilo/rules/*.md`)

- Confirm each rule file has a title heading.
- Confirm rules are referenced in `kilo.jsonc` `instructions`.
- Avoid duplicating governance documentation; reference it instead.

### Commands (`.kilo/commands/*.md`)

- Confirm each command has valid frontmatter (`description`, optional `agent`, `model`, `subtask`).
- Confirm commands route to the Chief Orchestrator (`agent: chief-orchestrator`).
- Confirm command steps respect governance and approval rules.

### Configuration (`kilo.jsonc`)

- Use only officially supported keys (`$schema`, `model`, `instructions`, `provider`, etc.).
- Do not commit API keys, tokens, or credentials.
- Review provider/model configuration against your installed Kilo version's documentation.

### Validation and automation

- Run `python3 scripts/validate.py` after changes and fix critical errors.
- Review GitHub Actions workflow results on push/pull request.
- Update `scripts/validate.py` when you add new files or conventions to check.

### Kilo compatibility

- Check the official Kilo documentation for changes to agent, skill, rule, and command formats when you upgrade Kilo.
- Some capabilities depend on the installed Kilo version; verify behavior in your environment.

### Free-only policy

- Preserve the free-only requirement: no paid providers, subscriptions, or credits.
- Review any new dependency or integration for cost before adding.

### Handling GitHub Actions failures

- If the validation workflow fails, inspect the run output for critical errors.
- Fix `scripts/validate.py` errors in the repository before merging.
- Do not disable the workflow or weaken checks without repository-owner approval.
