# Task Lifecycle

## Statuses

Created, Analyzed, Ready, In Progress, Blocked, Under Review, Changes Requested, Verified, Accepted, Rejected, Cancelled.

## Valid transitions

- Created -> Analyzed (orchestrator analyzes request/context)
- Analyzed -> Ready (dependencies satisfied, assignment prepared)
- Ready -> In Progress (assigned agent starts)
- In Progress -> Blocked (dependency/failure/clarification)
- In Progress -> Under Review (deliverable submitted)
- Under Review -> Changes Requested (review fails criteria)
- Under Review -> Verified (independent verification passes)
- Changes Requested -> In Progress (corrections)
- Verified -> Accepted (Product Owner accepts)
- Any non-terminal -> Rejected (Product Owner rejects)
- Any non-terminal -> Cancelled (orchestrator with justification)

## Authority

- Orchestrator: Created, Analyzed, Ready, Blocked, Changes Requested, Cancelled.
- Assigned agent: requests In Progress/Under Review; cannot self-accept or self-verify.
- Reviewer/QA/Security: Verified or Changes Requested.
- Product Owner: Accepted or Rejected.

## Rules

- No transition to Verified without evidence.
- No Accepted without Verified.
- No premature completion: required inputs, deliverables, acceptance criteria, verification must be satisfied.
- Invalid transitions are rejected and reported.
- Blocked tasks identify blocking dependency or issue.
