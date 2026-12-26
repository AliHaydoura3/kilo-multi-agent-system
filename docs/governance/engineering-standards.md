# Engineering Standards

## Readability, maintainability, modularity

- Code must be readable, consistently formatted, and self-explanatory.
- Prefer small, focused modules with single responsibilities.
- Separate concerns; avoid mixing business logic, presentation, and infrastructure.
- Avoid premature abstraction; introduce abstractions when justified by reuse or clarity.

## Naming

- Use consistent, descriptive names for files, functions, types, and variables.
- Follow the conventions of the chosen stack once selected; document deviations.

## Error handling

- Handle errors explicitly; do not swallow or ignore them.
- Propagate errors with context; fail fast on invalid state.
- Distinguish recoverable and unrecoverable errors.

## Validation

- Validate all inputs at system boundaries (user input, external APIs, files).
- Reject invalid data early with clear errors.
- Do not trust internal callers implicitly where boundaries exist.

## Logging

- Log meaningful events at appropriate levels.
- Do not log secrets, credentials, or personal data.
- Avoid excessive or noisy logging.

## Interfaces and contracts

- Document public interfaces, APIs, and data contracts.
- Keep contracts stable; version changes that break compatibility.

## Performance, reliability, accessibility

- Consider performance, reliability, and accessibility where relevant to the change.
- Do not optimize prematurely; measure when claims are made.

## Stack neutrality

No language, framework, or architecture is prescribed by this document. Prescriptions are added only after the stack is selected and recorded in an ADR.
