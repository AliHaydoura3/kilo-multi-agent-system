# Verification Example

Hypothetical feature: "User profile editing".

1. Create parent task `TASK-100` (feature) status Created.
2. Decompose into subtasks:
   - `TASK-101` requirements analysis (Business Analyst) depends on none.
   - `TASK-102` API design (Backend) depends on `TASK-101`.
   - `TASK-103` UI design (Frontend) depends on `TASK-101`.
   - `TASK-104` implementation (Backend/Frontend) depends on `TASK-102`, `TASK-103`.
   - `TASK-105` tests (QA) depends on `TASK-104`.
   - `TASK-106` security review depends on `TASK-104`.
   - `TASK-107` integration depends on `TASK-105`, `TASK-106`.
3. Assign independent `TASK-101` first.
4. `TASK-102` and `TASK-103` blocked until `TASK-101` verified; then parallel.
5. `TASK-104` blocked until both designs verified.
6. Collect implementation results; move to Under Review.
7. Initiate independent review (Code Reviewer/QA/Security).
8. Record verification evidence; move to Verified.
9. Request human acceptance; move to Accepted or Rejected.
