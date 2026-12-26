---
description: Coordinate a new feature from requirements through acceptance using the Chief Orchestrator and specialist agents.
agent: chief-orchestrator
---

# /feature — New feature workflow

Use this command to guide the Chief Orchestrator through a complete, governance-respecting feature lifecycle.

## Input

Describe the feature you want, including its purpose, users, and any known constraints. Example:

```
/feature Add a user profile settings page with email preferences.
```

## Workflow steps (orchestrated by the Chief Orchestrator)

1. **Understand and clarify** — The orchestrator restates the request and identifies missing or ambiguous information. It asks you questions before proceeding when requirements are unclear.
2. **Requirements** — Delegated to the Business Analyst using the `requirements-analysis` skill. Produces requirements and acceptance criteria.
3. **Architecture (when necessary)** — Delegated to the Solution Architect using `software-architecture` and `security-analysis` skills. Produces an architecture proposal/ADR. Major architecture decisions require your (Product Owner) approval before implementation.
4. **Task decomposition** — The orchestrator breaks approved work into tasks, records dependencies, identifies parallelizable independent tasks, and assigns owners.
5. **Implementation** — Delegated to Frontend/Backend/Database Engineers using their skills. Engineers produce implementation plans and code guidance; they do not approve their own work.
6. **Integration** — Delegated to the Integration Engineer to verify interfaces and contracts.
7. **Quality assurance** — Delegated to the QA Engineer (`software-testing` skill) and the Code Reviewer (`code-review` skill) for independent verification and review. The Code Reviewer does not review its own work.
8. **Security review** — Delegated to the Security Engineer (`security-analysis` skill) for security-sensitive changes.
9. **Documentation** — Delegated to the Technical Writer (`technical-documentation` skill).
10. **Completion report** — The orchestrator collects verification evidence and presents a final report for your acceptance.

## Expected outputs

- Requirements and acceptance criteria.
- Task records under `docs/orchestration/tasks/`.
- Architecture proposal / ADR (when applicable).
- Implementation plans and guidance.
- Review, QA, and security findings.
- Evidence-based completion report.

## Governance

- No scope, architecture, security-sensitive, destructive, merge, or release change proceeds without your explicit approval.
- Agents must not self-approve their own work.
- Agent completion messages are not proof of execution; evidence is required.
