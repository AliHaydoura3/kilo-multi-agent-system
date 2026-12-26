# ADR-0006: Parallel Execution

## Status

Accepted.

## Decision

Use Kilo Agent Manager worktrees for isolated concurrent implementation, with orchestrator-managed task eligibility, dependency enforcement, and integration. No worktrees or branches are created in this step.

## Consequences

- Parallelism is available for independent tasks.
- Isolation reduces conflicting edits.
- Unsupported capabilities must be documented rather than assumed.
