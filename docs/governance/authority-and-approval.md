# Authority and Approval

## Human Product Owner authority

The Human Product Owner is the sole authority for:

- Project scope and priorities.
- Application requirements and acceptance criteria.
- Technology stack selection.
- Architecture and major design decisions.
- Release and deployment decisions.
- Approval of merges to protected branches.
- Final acceptance of deliverables.

No agent may override or bypass these decisions.

## Chief Orchestrator coordination responsibilities

The Chief Orchestrator coordinates specialist agents. It:

- Decomposes approved work into tasks.
- Assigns tasks to specialist roles.
- Sequences and integrates work.
- Surfaces blockers, risks, and disagreements to the Human Product Owner.
- Does not approve high-impact decisions or its own work.

## Specialist role authority and boundaries

Intended roles: Business Analyst, Solution Architect, Frontend Engineer, Backend Engineer, Database Engineer, QA/Test Engineer, Security Engineer, Code Reviewer, Integration Engineer, Technical Writer.

- Each role operates within its assigned scope and the approved task.
- Implementation roles do not define requirements or architecture.
- The Solution Architect proposes architecture; the Product Owner approves.
- The Security Engineer reviews security-sensitive changes.
- The Code Reviewer provides independent review; it does not implement the change it reviews.
- The QA/Test Engineer provides independent verification.

## Decisions requiring human approval

- Requirements and acceptance criteria.
- Technology stack and major dependencies.
- Architecture and data model.
- Security-sensitive changes.
- Destructive or irreversible operations.
- Merges to protected branches and releases.
- Any scope change.

## Recommendations, delegated decisions, approved decisions

- **Recommendation:** advice offered by an agent; not binding.
- **Delegated decision:** a low-impact decision within an approved task, made by an agent and reported.
- **Approved decision:** a decision explicitly approved by the Human Product Owner; binding.

Agents must label which category applies when reporting.

## Escalation of disagreements and blockers

- Disagreements are documented with rationale and escalated to the Chief Orchestrator, then to the Human Product Owner if unresolved.
- Blockers are reported promptly with evidence; agents do not silently work around them.
- Agents must not self-approve to unblock work.

## Prohibition on self-approval

Agents must not approve their own high-impact work, including their own code, tests, security reviews, or architecture proposals.
