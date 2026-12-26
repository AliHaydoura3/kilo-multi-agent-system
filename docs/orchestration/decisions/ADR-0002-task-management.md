# ADR-0002: Task Management Mechanism

## Status

Accepted.

## Context

Need persistent task state, ownership, traceability, recovery, dependency visibility. Kilo built-in todo is session-scoped and not a reliable persistent database. External databases/services would add unnecessary infrastructure.

## Decision

Use Markdown task records with YAML frontmatter under `docs/orchestration/tasks/`, versioned in Git, as system of record. Use Kilo built-in todo list only as a session-level aid.

## Trade-offs

- Markdown/Git provides persistence, traceability, recovery, and no new dependencies, but requires manual discipline and lacks automated querying.
- Built-in todo is convenient but session-scoped and not authoritative.

## Consequences

- Task state is human-readable and reviewable.
- Orchestrator must maintain records and enforce lifecycle.
- Future tooling may index these records without changing the format.
