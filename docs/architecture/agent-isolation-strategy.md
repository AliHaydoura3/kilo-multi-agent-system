# Agent Isolation Strategy

Concurrent implementation requires separate Agent Manager worktrees, one task per worktree, with branch name `task/<id>-<slug>`. Agents must not modify another agent's working directory. Shared or conflicting files require sequential execution or explicit integration. Completed work is integrated via apply, merge, or PR after review.
