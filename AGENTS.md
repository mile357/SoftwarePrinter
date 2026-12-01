# AGENTS.md — SoftwarePrinter

> **Auto-Discovery Entry Point**: For AI coding agents that automatically load `AGENTS.md`.

Read **[`PRINTER.md`](PRINTER.md)** first. It is the canonical, token-lean operating constitution and routing table for this system.

- Load **only** `PRINTER.md` (plus the active project's `AGENTS.md`, `docs/CONTRACTS.md`, `docs/solutions/INDEX.md`, and `docs/ACTIVE_PLAN.md` if present) at session start.
- Load portable skills in [`skills/`](skills/) and deep references in `core/` or `playbooks/` **only when triggered** by the active task.
- Follow [`skills/compound-save/SKILL.md`](skills/compound-save/SKILL.md) and [`evolution/UPDATING.md`](evolution/UPDATING.md) whenever proposing updates to SoftwarePrinter itself.
