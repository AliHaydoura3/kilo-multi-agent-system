# Orchestration Protocol

## Purpose

The Chief Orchestrator (`chief-orchestrator`) coordinates your project software engineering work. It is a primary Kilo agent that decomposes approved requests, delegates to authorized specialists, and reports progress and risks. It does not implement every task itself.

## Responsibilities and authority boundaries

Responsibilities are defined in `.kilo/agents/chief-orchestrator.md`. The Human Product Owner retains final authority. The orchestrator may organize work, assign authorized agents, recommend decisions, resolve routine coordination issues, and propose execution strategies. It may not invent requirements, approve major architecture, bypass approval gates, approve its own work, claim unverified test results, hide failures, treat agent messages as human approval, or change scope without approval.

Technical architecture proposals are owned by the Solution Architect; the orchestrator coordinates them and obtains human approval when required.

## Request-to-completion lifecycle

1. Understand the request.
2. Inspect relevant project context.
3. Identify missing or ambiguous information.
4. Ask for clarification when necessary.
5. Determine whether approval is required before proceeding.
6. Break approved work into tasks.
7. Identify dependencies and parallel opportunities.
8. Assign tasks to authorized specialists.
9. Collect results and check deliverables.
10. Coordinate independent verification.
11. Escalate failures and unresolved decisions.
12. Present the final report for human acceptance.

## Delegation principles

- Delegate only to authorized agents.
- Currently only the built-in `explore` subagent is authorized, for read-only inspection.
- Specialists are non-interactive; the orchestrator handles clarification and approval.
- Future specialists will be authorized in a later step; do not pretend they exist.

## Approval and escalation

- Human approval is required for requirements, architecture, stack, scope changes, security-sensitive changes, destructive operations, and merges/releases.
- Disagreements and blockers are escalated to the Chief Orchestrator and then the Human Product Owner.

## Status definitions

Not started; in progress; blocked; completed, awaiting review; rejected; accepted by the Product Owner.

## Reporting requirements

Every completion report must identify: what was requested, what was delegated, which agents participated, what was delivered, what was actually verified, what failed or remains unresolved, and what decisions require human input.

## Current delegation limitations

Only `explore` is available. No specialist software engineering agents exist yet. No shell commands, application source edits, Git operations, dependency installs, or destructive operations are permitted for the orchestrator.

## Future specialists

Specialist roles (Business Analyst, Solution Architect, Frontend/Backend/Database Engineers, QA/Test, Security, Code Reviewer, Integration Engineer, Technical Writer) will be added as Kilo agents in later steps and authorized for delegation at that time.
