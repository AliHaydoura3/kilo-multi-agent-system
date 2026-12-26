# Delegation Protocol

The Chief Orchestrator:

1. Selects specialist based on task type and authorized agents defined under `.kilo/agents/`.
2. Prepares assignment with task ID, objective, context, constraints, deliverables, acceptance criteria, verification requirements.
3. Provides sufficient context and required inputs.
4. Defines expected deliverables and evidence.
5. Monitors progress via task status; does not assume completion from messages.
6. Handles clarification requests from specialists; specialists are non-interactive with the Product Owner.
7. Evaluates returned results against acceptance criteria and evidence.
8. Requests corrections (Changes Requested) when needed.
9. Escalates blockers, unresolved decisions, and approval needs to Product Owner.

Agent completion messages are not proof of successful execution; evidence is required.
