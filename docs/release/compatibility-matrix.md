# Compatibility Matrix

## Kilo features

| Feature | Status | Notes |
|---|---|---|
| Agent definitions (`.kilo/agents/*.md`) | Implemented | 11 agents defined; `mode: primary` / `subagent` |
| Skills (`.kilo/skills/*/SKILL.md`) | Implemented | 10 skills with `name`/`description` frontmatter |
| Project rules (`.kilo/rules/*.md`) | Implemented | 7 rules loaded via `kilo.jsonc` `instructions` |
| Project configuration (`kilo.jsonc`) | Implemented | Loads `AGENTS.md` and rules as instructions |
| Agent permissions | Implemented | Least-privilege `permission` blocks per agent |
| Task/todo tools | Documented | Referenced in agent instructions; not configured in repo |
| Model/provider configuration | User-supplied | Must be added by user; no credentials in repo |
| MCP servers | Documented only | No MCP servers configured |
| Agent Manager worktrees | Documented only | Parallel execution strategy documented, not configured |

## Free-only policy

- No paid APIs, subscriptions, or credit-based services required.
- Users supply their own free model provider or local models.
- No commercial service is required for core functionality.

## Version dependencies

- Agent, skill, and rule formats follow Kilo conventions verified against official documentation.
- Some capabilities depend on the installed Kilo version.
