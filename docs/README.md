# Documentation

This directory contains project, governance, and architecture documentation.

## Sections

- `project/` — project purpose, scope, stakeholders, and open questions.
- `governance/` — authority, engineering standards, security, Git, testing, tool permissions, model selection, and quality policies.
- `architecture/` — architecture documentation, agent architecture, and decision records (ADRs).
- `workflow/` — AI-assisted engineering workflow documentation, including orchestration.
- `orchestration/` — task management, lifecycle, delegation, coordination, decision records, and end-to-end workflow.
- `quality/` — quality gates, testing and verification, code quality, verification evidence, failure recovery, acceptance, and report templates.
- `release/` — installation, compatibility, maintenance, and license decision guides.
- `integrations/` — candidate integration documentation.
- `knowledge/` — reusable project knowledge categories.

## Conventions

- Governance documents define mandatory policy and require human approval to change.
- Architecture decisions are recorded as ADRs under `architecture/decisions/`.
- Documents cross-reference one another; prefer links over duplication.
- Established, proposed, and unresolved decisions are distinguished explicitly.

This repository is a reusable Kilo multi-agent engineering system. It contains no application source code or stack-specific configuration.
