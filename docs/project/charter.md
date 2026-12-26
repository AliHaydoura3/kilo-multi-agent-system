# Project Charter

## Purpose

your project is a software project whose application requirements, technology stack, architecture, and domain model are not yet finalized. This charter defines the project's purpose and scope at the foundation level and records what remains undecided.

## Primary deliverable

The application is the primary deliverable. Engineering standards, governance, and the AI-assisted workflow exist to support its development; they are not the product.

## Role of the AI-agent workflow

The project will eventually use specialized AI agents coordinated by a Chief Orchestrator, with human supervision and approval, running in Kilo Desktop on Linux. The workflow is a means of developing the application, not a replacement for human ownership. Intended roles are documented in `docs/governance/authority-and-approval.md`.

No agent configuration files, skills, MCP configurations, workflows, or automation scripts have been created. The Kilo-specific implementation is deferred to later steps.

## Stakeholders and human ownership

- **Human Product Owner:** holds final authority over scope, requirements, architecture, stack, release, and approval. See `docs/governance/authority-and-approval.md`.
- **Development team:** humans and, eventually, AI agents acting under delegated authority.
- **Users and customers:** not yet defined; requirements pending.

## Scope

In scope at this stage: repository organization, engineering governance, documentation structure, and the organizational model for AI-assisted development.

Out of scope at this stage: application requirements, business domain, technology stack, architecture, source code, tests, and deployment.

## Unknowns and decisions awaiting confirmation

- Application purpose and business requirements.
- Target users and stakeholders.
- Technology stack (languages, frameworks, libraries).
- Architecture and deployment model.
- Domain model and data storage.
- Testing framework and tooling.
- Branching and release strategy details.
- Security and compliance requirements.

These are unresolved and must not be invented by agents. Clarification must be requested before proceeding.
