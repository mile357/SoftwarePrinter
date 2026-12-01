---
name: compound-save
description: "Extract reusable engineering lessons, run 4-way stale-knowledge triage (Duplicate, Contradiction, Superseded, Complementary), enforce data-classification boundaries, and save to project docs/solutions/ or propose a SoftwarePrinter update."
---

# Compound Save Skill

Use this workflow after solving a non-obvious bug, discovering a recurring failure mode, or refining a preference that should persist across sessions.

## Procedure

1. **Run the Promotion Test** (see [`../../evolution/UPDATING.md`](../../evolution/UPDATING.md)):
   - Applies to **this project only** → Save in the project's `docs/solutions/` using [`../../templates/SOLUTION_NOTE.md`](../../templates/SOLUTION_NOTE.md).
   - Applies to **2+ project types** → Propose a **SoftwarePrinter** update (`core/*.md` for universal rules; `playbooks/*.md` for stack-specific gotchas).
   - If nothing genuinely changes a future decision or prevents a recurring regression, say so and skip saving.
2. **Enforce Data-Classification Boundaries**:
   - Strip or refuse credentials, tokens, private LAN IPs/URLs, personal names, machine-specific paths, and sensitive employer/business/family details before proposing any text.
3. **Run 4-Way Stale-Knowledge Triage (Read-Only First)**:
   - Search existing `docs/solutions/INDEX.md` (and notes) or SoftwarePrinter files by topic, filename, and alternate wording.
   - Classify overlaps per [`../../evolution/UPDATING.md`](../../evolution/UPDATING.md#4-stale-knowledge-triage--conflict-resolution): **Duplicate** (skip/link), **Contradiction** (quote both & resolve), **Superseded** (update in place or mark old note `Status: superseded`), or **Complementary** (keep both, cross-link if helpful).
4. **Propose & Wait for Approval**:
   - Show the exact target path, triage outcome, and full proposed wording (or concise diff).
   - **Never mutate SoftwarePrinter silently** — wait for explicit Builder approval before editing SoftwarePrinter files.
5. **Save, Index & Verify**:
   - After saving a project solution note, run `python3 scripts/build_solution_index.py` (if present) to keep `docs/solutions/INDEX.md` synced.
   - After updating SoftwarePrinter, run `python3 scripts/check_printer.py` and verify the written file and links on disk.
