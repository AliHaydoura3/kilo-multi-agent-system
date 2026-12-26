# Dependency Management

- Dependencies are recorded as task IDs in each task's `dependencies` field.
- A task is blocked if any dependency is not Verified/Accepted or is Cancelled/Rejected.
- Dependency completion is verified via recorded evidence and status, not agent messages.
- Independent tasks have no unresolved dependencies and no conflicting file/resource scope.
- Parallel execution requires orchestrator approval and non-conflicting scopes.
- Dependency failure propagates: downstream tasks move to Blocked and are reported.
- Circular dependencies are prohibited; orchestrator must detect and reject them before assignment.
- Reassignment or splitting does not bypass dependency rules.
