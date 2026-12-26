# Installation Guide

This guide walks a developer through installing, configuring, and verifying the Kilo Multi-Agent System from a clean environment.

## 1. Prerequisites

- Kilo Desktop or Kilo CLI installed on your machine.
- A Git client to clone the repository.
- A free model provider account (optional, if you want agents to generate responses). Examples of free providers include locally-run open-source models or providers offering a free tier. You supply your own provider configuration and API credentials; this repository does not include them.

## 2. Obtain the repository

```bash
git clone https://github.com/AliHaydoura3/kilo-multi-agent-system.git
cd kilo-multi-agent-system
```

Do not commit, push, or force-push changes unless you are the repository maintainer.

## 3. Open the repository in Kilo

- **Kilo Desktop:** Open the cloned folder as a project.
- **Kilo CLI:** Run Kilo from the cloned folder so it discovers the project-level `kilo.jsonc` and `.kilo/` directory.

Kilo searches configuration directories in this order (global first, then project, with project taking precedence on conflicts):
- Global: `~/.config/kilo/kilo.jsonc`
- Project: `kilo.jsonc` (repository root) or `.kilo/kilo.jsonc`

This repository ships a project-level `kilo.jsonc` at the repository root.

## 4. Verify project configuration is discovered

Confirm the following exist in the repository:

- `kilo.jsonc` — project configuration, loads `AGENTS.md` and `.kilo/rules/*.md` as instructions.
- `AGENTS.md` — repository-wide agent instructions.
- `.kilo/agents/*.md` — agent definitions (Chief Orchestrator + 10 specialists).
- `.kilo/skills/*/SKILL.md` — reusable skills.
- `.kilo/rules/*.md` — project rules.

Kilo discovers agents from `.kilo/agents/`, skills from `.kilo/skills/<name>/SKILL.md`, and rules from `.kilo/rules/` as referenced by `kilo.jsonc`.

## 5. Configure provider and model

Provider and model credentials are user-specific and must never be committed to this repository.

Add or edit your Kilo configuration (project `kilo.jsonc`, `.kilo/kilo.jsonc`, or global `~/.config/kilo/kilo.jsonc`) to set your preferred model:

```jsonc
{
  "$schema": "https://app.kilo.ai/config.json",
  "model": "provider/free-model",
  "instructions": [
    "AGENTS.md",
    ".kilo/rules/*.md"
  ],
  "provider": {
    "example-provider": {
      "options": {
        "apiKey": "${YOUR_API_KEY}"
      }
    }
  }
}
```

Replace `provider/free-model` and `example-provider` with values supported by your installed Kilo version and chosen free provider. Never commit real API keys or tokens.

Use only free providers or locally-run models to comply with the project's free-only policy. Do not configure paid APIs, subscriptions, or credit-based services.

## 6. Verify agent and skill discovery

After opening the project and configuring a model:

1. Confirm the Chief Orchestrator (`chief-orchestrator`) is available as a **primary agent** (selectable as your active agent in Kilo).
2. Confirm the ten specialist agents exist under `.kilo/agents/` as **subagents**:
   - `business-analyst`
   - `solution-architect`
   - `frontend-engineer`
   - `backend-engineer`
   - `database-engineer`
   - `qa-engineer`
   - `security-engineer`
   - `code-reviewer`
   - `integration-engineer`
   - `technical-writer`
3. Confirm skills are available under their respective names (for example, `requirements-analysis`, `software-architecture`, `software-testing`, `security-analysis`, `code-review`, `integration-engineering`, `technical-documentation`).

### Primary agents vs subagents

- The Chief Orchestrator is a **primary agent**: you select it as your active agent and it coordinates everything.
- The ten specialists are **subagents**: they are not selected directly as your active agent. Instead, the Chief Orchestrator delegates tasks to them when you use a command (for example `/feature`) or ask the orchestrator to break down work. You do not invoke subagents from the agent picker.

### Commands, rules, and skills

- **Commands** (`/feature`, `/fix`, `/review`) are reusable workflows under `.kilo/commands/` routed to the Chief Orchestrator.
- **Rules** (`.kilo/rules/*.md`) are project-wide instructions loaded via `kilo.jsonc` and apply to all agents.
- **Skills** (`.kilo/skills/*/SKILL.md`) are reusable capability procedures referenced by agent skill permissions.

Exact discovery and invocation steps depend on your Kilo version and UI. Refer to your Kilo documentation for the agent picker and command execution location.

## 7. Permissions and approvals

The agent definitions enforce least privilege:

- Analysis agents (Business Analyst, Solution Architect, Security Engineer, Code Reviewer) are read-oriented; they cannot run shell commands or modify application source.
- Implementation engineers can edit documentation and request edits to other files (marked `ask`), but cannot run shell commands.
- The Chief Orchestrator can edit `docs/workflow/**` and `docs/orchestration/**`, delegate to specialists, maintain its task list, and ask questions. It cannot run shell commands.
- All agents deny destructive operations, external directory access, and unapproved network access.

Human approval is required for scope changes, architecture decisions, security-sensitive changes, destructive operations, merges, and releases. Agents must not self-approve their own work.

## 8. Practical first-use example

1. Select the Chief Orchestrator as your active agent.
2. Ask it to break down a small documentation or requirements task into subtasks.
3. Observe it delegate to the appropriate specialist (for example, `business-analyst` for requirements).
4. Review the specialist's output and confirm it stays within its stated boundaries.
5. Request human approval before any change that the governance documents mark as approval-required.

Do not ask agents to implement application features — this repository contains no application code or stack.

## 9. Troubleshooting

| Problem | Likely cause | Resolution |
|---|---|---|
| Agents not appearing | `.kilo/agents/` not discovered | Confirm Kilo is pointed at the cloned folder; check Kilo version supports `.kilo/agents/` |
| Skills not loading | `SKILL.md` missing `name`/`description` frontmatter | Confirm each `.kilo/skills/<name>/SKILL.md` has valid frontmatter |
| Rules not applied | `kilo.jsonc` `instructions` glob mismatch | Confirm `.kilo/rules/*.md` files exist and the glob matches |
| Provider/model errors | Missing or invalid provider config | Configure a free provider in your Kilo config; never commit credentials |
| Permission denied on edit | Agent lacks `edit` permission for the path | Review agent `.kilo/agents/*.md` permission blocks |

If a feature does not behave as described, verify it against the documentation for your installed Kilo version. Some capabilities described in this repository are architectural strategies (for example, parallel execution via Agent Manager worktrees) that require additional Kilo features not configured in this repository.

## 10. Updating the system

Pull updates from the remote repository:

```bash
git pull
```

After pulling, re-verify agent, skill, and rule discovery. Review any new or changed `.kilo/` files for permission or configuration changes before resuming work.
