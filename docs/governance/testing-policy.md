# Testing Policy

## Importance

Automated and manual testing are required to provide evidence of correctness. Claims of success require supporting test results.

## Test levels

- **Unit:** individual components in isolation.
- **Integration:** interactions between components.
- **System:** end-to-end behavior of the application.
- **Acceptance:** validation against requirements and acceptance criteria.

## Traceability

- Tests must be linked to requirements and acceptance criteria.
- Changes must include or update relevant tests.

## Reporting

- Agents must report actual test results, including failures.
- No fabricated test evidence or unsupported claims of success.

## Regression

- Relevant regression tests must be run for changes.
- Regressions must be fixed or explicitly reported.

## Framework neutrality

No test framework is prescribed before the technology stack is chosen. Framework selection is recorded in an ADR.
