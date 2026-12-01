---
name: compound-save
description: "Extract reusable engineering lessons, run 4-way stale-knowledge triage (Duplicate, Contradiction, Superseded, Complementary), enforce data-classification boundaries, and save to project docs/solutions/ or propose a SoftwarePrinter update."
---

# Compound Save Skill

> **Mandatory Load Gate**: Do **not** save notes or propose updates from this shim alone. Read the canonical governance spec below before acting.

## 1. Load Canonical Specs
- **Always read**: [`../../evolution/UPDATING.md`](../../evolution/UPDATING.md)
- **For project-local notes**: Also read [`../../templates/SOLUTION_NOTE.md`](../../templates/SOLUTION_NOTE.md) and the project's `docs/solutions/INDEX.md` (if present).

## 2. Execution & Verification Gates
1. Apply the 2-question Promotion Test, Data-Classification boundary, and 4-way Stale-Knowledge Triage from [`../../evolution/UPDATING.md`](../../evolution/UPDATING.md) (read-only first).
2. Show the target path, triage outcome, and exact proposed wording; **never mutate SoftwarePrinter silently** — wait for Builder approval.
3. After saving: run `python3 scripts/build_solution_index.py` (project notes) or `python3 scripts/check_printer.py` (SoftwarePrinter updates).
