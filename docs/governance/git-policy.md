# Git Policy

## Branches and commits

- Branches isolate work; commits record coherent, reviewable changes.
- Commit messages must be meaningful, describing intent and scope.
- Agents must not silently rewrite shared history (force-push, rebase of shared branches, amend of published commits) without explicit approval.

## Pull requests and review

- Changes are submitted via pull requests with clear descriptions.
- Review is required before merge; independent review preferred.
- Agents report actual test results in PRs; no fabricated evidence.

## Protected branches and releases

- Merges to protected branches and releases require human approval.
- Agents do not merge or release without explicit instruction.

## Parallel agent work and conflict resolution

- Parallel work uses isolated branches to avoid conflicts.
- Conflicts are resolved carefully with review; not auto-resolved blindly.
- Branch isolation and integration are coordinated by the Chief Orchestrator.
- No assumption is made about specific Kilo features; implementation details are deferred.
