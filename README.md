# Kilo Multi-Agent System

## Project purpose

your project is a software project. Its application requirements, technology stack, architecture, and domain model have not yet been finalized. The application is the primary deliverable.

This repository is the single repository for the project: it will contain the application source code, application documentation, engineering standards and governance, and the future Kilo AI-agent team configuration and AI-assisted development workflows. No separate repository is created for the AI-agent team.

## Current status

- **Status:** Foundation phase. No application source code, architecture, or domain model has been defined.
- **Technology stack:** Not yet selected.
- **Architecture:** Not yet defined.
- **Requirements:** Not yet finalized.

Decisions that are **not yet finalized** are listed in [`docs/project/charter.md`](docs/project/charter.md) and in the architecture decision records under [`docs/architecture/decisions/`](docs/architecture/decisions/).

## Repository organization

```
.
├── README.md
├── AGENTS.md
├── .gitignore
└── docs/
    ├── README.md
    ├── project/
    │   └── charter.md
    ├── governance/
    │   ├── authority-and-approval.md
    │   ├── engineering-standards.md
    │   ├── security-policy.md
    │   ├── git-policy.md
    │   └── testing-policy.md
    └── architecture/
        ├── README.md
        └── decisions/
            └── ADR-0001-project-organization.md
```

Application source code will be added under a top-level directory once the stack is selected. Documentation of the application itself will be added under `docs/` as it is developed.

## Development philosophy

- The application is the primary deliverable; AI-assisted engineering supports its development.
- Requirements, architecture, and technology decisions are made by humans and recorded before implementation.
- Agents do not invent requirements, select the stack, or define architecture without approval.
- Existing work is preserved; changes are reviewed and evidenced.
- Governance documents take precedence over agent convenience.

## AI-assisted engineering approach

The intended workflow uses Kilo Desktop on Linux as the primary agent-development environment. Specialized AI agents are coordinated by a Chief Orchestrator under human supervision and approval. The organizational model is documented in [`docs/governance/authority-and-approval.md`](docs/governance/authority-and-approval.md).

Intended roles: Human Product Owner, Chief Orchestrator, Business Analyst, Solution Architect, Frontend Engineer, Backend Engineer, Database Engineer, QA/Test Engineer, Security Engineer, Code Reviewer, Integration Engineer, Technical Writer.

These are intended roles. No agent configuration files, skills, MCP configurations, workflows, or automation scripts have been created. The Kilo-specific implementation will be addressed in later steps.

## Documentation

- [Documentation index](docs/README.md)
- [Project charter](docs/project/charter.md)
- [Authority and approval](docs/governance/authority-and-approval.md)
- [Engineering standards](docs/governance/engineering-standards.md)
- [Security policy](docs/governance/security-policy.md)
- [Git policy](docs/governance/git-policy.md)
- [Testing policy](docs/governance/testing-policy.md)
- [Architecture](docs/architecture/README.md)
- [Installation guide](docs/release/installation-guide.md)

## Agent instructions

AI agents working in this repository must follow [`AGENTS.md`](AGENTS.md).
