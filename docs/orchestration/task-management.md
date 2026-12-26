# Task Management

## Task representation

Each task is a Markdown record with YAML frontmatter and sections. Required fields:

- `id`: unique task identifier (e.g. `TASK-001`).
- `parent`: parent task or feature identifier, when applicable.
- `title`, `objective`.
- `description`, `context`.
- `assigned_agent`.
- `priority`: low | medium | high | critical.
- `status`.
- `dependencies`: list of task IDs.
- `required_inputs`.
- `expected_deliverables`.
- `acceptance_criteria`.
- `constraints`.
- `verification_requirements`.
- `created_at`, `updated_at`, `created_by`, `updated_by`.
- `completion_evidence`.

## Task operations

- Create: orchestrator creates task with status `created`; no duplicate active assignments without justification.
- Update: only status/field updates with evidence; record updated_at/by.
- Reassign: allowed only when not in progress or with documented justification; no silent reassignment.
- Split: parent remains; child tasks reference parent; dependencies propagated.
- Cancel: set `cancelled` with reason; downstream dependencies marked blocked.
- Complete: only after verification evidence and required review; status `verified` then `accepted` by Product Owner.

## Ownership and tracking

Task records live under `docs/orchestration/tasks/` (one file per task) and are versioned in Git. Kilo's built-in todo list is a session aid only and is not the system of record.
