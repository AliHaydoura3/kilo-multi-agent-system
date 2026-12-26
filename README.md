# Kilo Multi-Agent System

A reusable, open-source multi-agent engineering system for Kilo. It provides a Chief Orchestrator, ten specialist agents, skills, governance, task management, parallel execution strategy, tools, model strategy, quality assurance, and end-to-end workflow documentation.

## What this repository provides

This repository is a **generic, standalone Kilo multi-agent system**. It contains:

- **Chief Orchestrator** (primary agent) — coordinates work, delegates to specialists, tracks tasks, enforces quality gates, and reports to the human Product Owner.
- **Ten specialist subagents** — Business Analyst, Solution Architect, Frontend Engineer, Backend Engineer, Database Engineer, QA Engineer, Security Engineer, Code Reviewer, Integration Engineer, Technical Writer.
- **Kilo skills** — reusable capability procedures (requirements analysis, software architecture, frontend/backend/database engineering, software testing, security analysis, code review, integration engineering, technical documentation).
- **Kilo project rules** — focused rule files loaded via `kilo.jsonc` instructions.
- **Governance** — authority and approval, engineering standards, security, Git, testing, tool permissions, model selection, and quality policies.
- **Task management** — task schema, lifecycle, dependency management, delegation protocol, and reporting.
- **Orchestration** — end-to-end workflow, workflow selection, state machine, human supervision, failure recovery, integration and synchronization.
- **Quality assurance** — quality gates, testing and verification, code quality, verification evidence, failure and recovery, acceptance and completion, plus report templates.
- **Templates** — test reports, code review reports, security review reports, verification evidence, failure reports.
- **Release documentation** — installation, compatibility, maintenance, and license decision guides.

## What this repository does NOT provide

- No application source code or stack-specific implementation.
- No configured MCP servers.
- No configured model provider or API credentials (you supply your own).
- No parallel execution infrastructure (Agent Manager worktrees) — only documented strategy.
- No application tests (no test framework is selected).

## Installation

See `docs/release/installation-guide.md`.

## Configuration

Kilo discovers agents, skills, and rules from `.kilo/`. Project configuration is in `kilo.jsonc` (repository root), which loads `AGENTS.md` and `.kilo/rules/*.md` as instructions. Provider/model configuration must be supplied by the user in their Kilo config and must never be committed.

## License

MIT License. See `LICENSE` and `docs/release/license-decision.md` for attribution status.

## Limitations

- MCP and parallel execution are documented strategies, not configured servers.
- Some Kilo capabilities depend on the installed Kilo version.
- This repository does not include application code, a technology stack, or a test framework.
