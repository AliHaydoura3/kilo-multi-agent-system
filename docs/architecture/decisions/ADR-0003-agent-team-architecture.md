# ADR-0003: Agent Team Architecture

## Status

Accepted.

## Decision

Implement the your project AI engineering team as Kilo agents: one primary Chief Orchestrator and ten specialist subagents, each with least-privilege permissions and defined responsibilities.

## Consequences

- Agent definitions are configuration, not application code.
- Specialists are authorized for delegation by the orchestrator in later steps.
- Human approval boundaries remain enforced.
