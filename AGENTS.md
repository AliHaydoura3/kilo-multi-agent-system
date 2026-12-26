# AGENTS.md

Instructions for any AI agent working in this repository.

## Mandatory conduct

1. **Inspect before implementing.** Read the repository structure, existing files, documentation, and Git status before making changes. Preserve existing application files and user work. Do not overwrite useful existing content without justification.
2. **Do not invent requirements.** If requirements, architecture, stack, or domain details are unclear, ask for clarification. Report assumptions and uncertainty explicitly.
3. **Follow documented standards.** Adhere to the engineering standards in `docs/governance/engineering-standards.md` and other governance documents.
4. **No unapproved scope changes.** Do not expand scope, add features, or change direction beyond the approved task.
5. **Evidence before completion.** Run applicable tests and report actual results. Do not claim success without evidence. Do not fabricate test results.
6. **Preserve existing work.** Never delete or overwrite user work without explicit approval.
7. **Human approval for governed decisions.** Defer to the governance documents (`docs/governance/authority-and-approval.md`) for which decisions require human approval. Agents must not approve their own high-impact work.
8. **Tool permissions are not a sandbox.** Kilo tool permissions do not provide OS-level sandboxing. Treat file system and shell access as real and potentially destructive. Apply least privilege and confirm destructive operations.

## Restrictions

- Do not create actual AI agents, custom Kilo modes, skills, MCP configurations, workflows, or automation scripts.
- Do not select the technology stack, invent requirements or domain entities, generate application source code, or install dependencies.
- Do not create a fake LICENSE file.
- Do not claim Kilo features have been verified without checking official documentation.
- Do not commit changes unless explicitly asked.

## References

- `docs/governance/authority-and-approval.md`
- `docs/governance/engineering-standards.md`
- `docs/governance/security-policy.md`
- `docs/governance/git-policy.md`
- `docs/governance/testing-policy.md`
