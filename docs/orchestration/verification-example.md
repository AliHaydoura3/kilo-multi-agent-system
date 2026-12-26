# Verification Example

Hypothetical feature: "User profile editing".

1. Create parent task `VAN-100` (feature) status Created.
2. Decompose into subtasks:
   - `VAN-101` requirements analysis (Business Analyst) depends on none.
   - `VAN-102` API design (Backend) depends on `VAN-101`.
   - `VAN-103` UI design (Frontend) depends on `VAN-101`.
   - `VAN-104` implementation (Backend/Frontend) depends on `VAN-102`, `VAN-103`.
   - `VAN-105` tests (QA) depends on `VAN-104`.
   - `VAN-106` security review depends on `VAN-104`.
   - `VAN-107` integration depends on `VAN-105`, `VAN-106`.
3. Assign independent `VAN-101` first.
4. `VAN-102` and `VAN-103` blocked until `VAN-101` verified; then parallel.
5. `VAN-104` blocked until both designs verified.
6. Collect implementation results; move to Under Review.
7. Initiate independent review (Code Reviewer/QA/Security).
8. Record verification evidence; move to Verified.
9. Request human acceptance; move to Accepted or Rejected.
