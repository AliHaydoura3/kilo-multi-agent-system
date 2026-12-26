---
description: Investigate a bug, propose and implement a minimal fix, and verify it with regression coverage.
agent: chief-orchestrator
---

# /fix — Bug fix workflow

Use this command to guide the Chief Orchestrator through investigating and fixing a defect.

## Input

Describe the bug, how to reproduce it, and observed vs. expected behavior. Example:

```
/fix The login form submits twice when the button is clicked rapidly.
```

## Workflow steps (orchestrated by the Chief Orchestrator)

1. **Investigate** — The orchestrator delegates to the appropriate specialist to inspect the issue and reproduce it when possible.
2. **Root cause** — Identify the underlying cause and document it.
3. **Propose fix** — Propose a minimal correction that addresses the root cause without changing scope.
4. **Obtain approval** — Present the proposed fix for your approval before implementation.
5. **Implement** — Delegated to the responsible engineer (Frontend/Backend/Database) using their skill. The engineer produces the fix and implementation guidance.
6. **Regression tests** — Delegated to the QA Engineer (`software-testing` skill) to add regression coverage where applicable.
7. **Independent verification** — Delegated to the Code Reviewer and/or QA Engineer to verify the fix independently. The engineer who implemented the fix does not verify it.
8. **Completion report** — The orchestrator collects evidence and presents the result for your acceptance.

## Expected outputs

- Reproduction steps and root-cause analysis.
- Approved fix proposal.
- Fix implementation and guidance.
- Regression test coverage (where applicable).
- Independent verification evidence.
- Evidence-based completion report.

## Governance

- Scope changes require your explicit approval.
- The implementing engineer must not verify its own fix.
- Agents must not self-approve their own work.
- Agent completion messages are not proof of execution; evidence is required.
