# Instruction Hierarchy

1. System and platform instructions.
2. Repository-wide instructions in `AGENTS.md`.
3. Kilo project rules in `.kilo/rules/*.md` loaded via `kilo.jsonc` `instructions`.
4. Agent-specific instructions in `.kilo/agents/*.md`.
5. Task-specific instructions and constraints.

Lower-level instructions must not override higher-level instructions, security policies, or human approval boundaries. Kilo loads project instructions from `kilo.jsonc`; rules are applied on next interaction.
