# Compatibility Matrix

## Kilo features

| Feature | Status | Notes |
|---|---|---|
| Agent definitions (`.kilo/agents/*.md`) | Implemented | 11 agents defined; `mode: primary` / `subagent`. Statically validated; runtime discovery depends on your Kilo version. |
| Skills (`.kilo/skills/*/SKILL.md`) | Implemented | 10 skills with `name`/`description` frontmatter. Statically validated. |
| Project rules (`.kilo/rules/*.md`) | Implemented | 7 rules loaded via `kilo.jsonc` `instructions`. |
| Project configuration (`kilo.jsonc`) | Implemented | Loads `AGENTS.md` and rules as instructions. Valid JSONC. |
| Agent permissions | Implemented | Least-privilege `permission` blocks per agent. Statically validated. |
| Task/todo tools | Documented | Referenced in agent instructions; not configured in the repo. |
| Reusable commands (`.kilo/commands/`) | Implemented | `/feature`, `/fix`, `/review`. Statically validated frontmatter. |
| Automated validation (`scripts/validate.py`) | Implemented | Runs locally and in GitHub Actions. Static validation only. |
| Model/provider configuration | User-configured | Must be added by you; no credentials in the repo. |
| MCP servers | Documented only | No MCP servers configured. |
| Agent Manager worktrees | Documented only | Parallel execution strategy documented, not configured. |

## Free-only policy

- No paid APIs, subscriptions, or credit-based services required.
- Users supply their own free model provider or local models.
- No commercial service is required for core functionality.

## Version dependencies

- Agent, skill, rule, and command formats follow Kilo conventions described in the official documentation.
- **Important:** "Implemented" means the file is present and statically valid. It does **not** mean runtime behavior was tested in Kilo. Some capabilities depend on the installed Kilo version. Verify against your installed Kilo documentation.
