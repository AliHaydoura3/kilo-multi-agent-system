---
description: Perform an independent engineering review of code, architecture, or documentation.
agent: chief-orchestrator
---

# /review — Independent engineering review

Use this command to request an independent review of a change, design, or document.

## Input

Identify what to review (files, ADR, design, or behavior) and any focus areas. Example:

```
/review Review the proposed API contract in docs/architecture/ for security and consistency.
```

## Workflow steps (orchestrated by the Chief Orchestrator)

1. **Assign reviewers** — Delegate to the Code Reviewer (`code-review` skill) for code quality, the Security Engineer (`security-analysis` skill) for security-sensitive changes, and/or the Integration Engineer (`integration-engineering` skill) for contract/interface concerns.
2. **Inspect** — Reviewers inspect correctness, security, maintainability, performance, and test coverage as applicable.
3. **Classify findings** — Classify findings by severity: Critical, High, Medium, Low, Informational.
4. **Report** — Each reviewer produces an actionable review report. The Code Reviewer does not review code it implemented.
5. **Recommend** — Reviewers recommend approval, changes, or rejection; they do not approve their own work.
6. **Completion report** — The orchestrator consolidates review findings and presents them for your decision.

## Expected outputs

- Review report(s) with classified findings.
- Severity classification (Critical, High, Medium, Low, Informational).
- Recommended actions (approve / request changes / reject).
- Consolidated review summary.

## Governance

- Reviewers are independent of the implementation they review.
- Reviewers must not approve their own work.
- Final acceptance or rejection requires your (Product Owner) decision.
- Agents must not self-approve their own work.
