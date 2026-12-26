# ADR-0001: Project Organization

## Status

Accepted.

## Context

The project needs a single home for application source, documentation, engineering governance, and the future AI-agent team configuration and workflows.

## Decision

1. Keep the application and its AI-agent workflow in one repository. No separate repository is created for the AI-agent team.
2. Use Kilo Desktop on Linux as the primary agent-development environment.
3. Use a human-supervised specialized-agent approach: a Chief Orchestrator coordinates specialist roles, with human approval for governed decisions.

## Rationale

A single repository keeps code, documentation, governance, and agent configuration consistent and versioned together. Kilo Desktop on Linux is the selected primary environment. Human supervision ensures governed decisions are approved by the Product Owner.

## Consequences

- One repository contains application and AI-engineering assets.
- Agent configuration is deferred; no agent files, skills, MCP configs, workflows, or automation scripts are created at this stage.
- Technology stack, architecture, and requirements remain undecided.

## Unresolved decisions

- Application requirements and domain model.
- Technology stack.
- Application architecture and deployment.
- Testing framework.
- Branching and release strategy details.
- Kilo-specific agent configuration (deferred to later steps).
