# Kilo Multi-Agent System

A reusable, open-source multi-agent engineering system for Kilo. It provides a Chief Orchestrator, ten specialist agents, skills, governance, task management, parallel execution strategy, tools, model strategy, quality assurance, and end-to-end workflow documentation.

## Capabilities

- Chief Orchestrator coordinates specialist agents.
- Specialist agents for analysis, architecture, frontend/backend/database engineering, QA, security, code review, integration, and technical writing.
- Kilo skills for reusable capabilities.
- Governance, task management, dependency tracking, parallel execution, quality gates, and human approval checkpoints.
- Free-only model and integration strategy.

## Installation

See `docs/release/installation-guide.md`.

## Configuration

Kilo discovers agents, skills, and rules from `.kilo/`. Provider/model configuration must be supplied by the user in `kilo.jsonc` or `.kilo/kilo.jsonc`.

## Limitations

- No application code or stack is included.
- MCP and parallel execution are documented strategies, not configured servers.
- Some Kilo capabilities depend on the installed version.
