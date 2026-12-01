# AGENTS.md — <Project Name>

> **Global Operating System**: This project follows **[SoftwarePrinter](https://github.com/mile357/SoftwarePrinter)** (boot from `PRINTER.md` only; load portable `skills/*/SKILL.md` and `core/*.md` / `playbooks/*.md` on demand when triggered).
>
> This file contains **only project-specific rules, paths, and verification gates** that extend or specialize SoftwarePrinter.

---

## 1. Project Overview & Target Hardware

- **Purpose**: <1–2 sentence description of what this app is — and explicitly what it is NOT.>
- **Target Form Factor(s)**: <e.g., Desktop + Tablet + Wall Touchscreen / Phone Companion / CLI>
- **Primary Audience**: <e.g., Household / Team / Learners ages 8–18 / Solo Builder>

---

## 2. Project-Specific Sources of Truth

- **Architecture & Contracts**: `docs/CONTRACTS.md`
- **Institutional Memory Index**: `docs/solutions/INDEX.md` *(scan at session start; after non-obvious fixes, add a note via `skills/compound-save/SKILL.md` and rebuild the index)*
- **Active Multi-Session Plan** *(optional, ephemeral)*: `docs/ACTIVE_PLAN.md` *(scan if present to resume multi-day slices; distill into `docs/CONTRACTS.md` / `docs/solutions/` and delete once the phase ships)*
- **Key Entry Points**:
  - Backend: `<e.g., server.py, engine/>`
  - Frontend: `<e.g., public/index.html, public/js/>`
  - Drop-In Modules / Content: `<e.g., public/extensions/, packs/>`

---

## 3. Project-Specific Verification Gate

Before finishing any change, run:

```bash
# Automated test suite
python3 -m unittest discover -s tests -v

# Baseline mechanical audit (copied from SoftwarePrinter templates/audit_baseline.py)
# python3 scripts/audit_baseline.py .

# Solution memory index parity (copied from SoftwarePrinter templates/build_solution_index.py)
# python3 scripts/build_solution_index.py --check docs/solutions

# Optional: install deterministic pre-commit hook from SoftwarePrinter templates/pre-commit.sh
```

- **Asset Cache-Busting Files** *(if applicable — keep `?v=N` in sync across all of these)*:
  - `<e.g., public/index.html, public/theme-boot.js, public/theme-engine.js, public/sw.js>`

---

## 4. Project-Specific Overrides or Active Panels

- **Visual System Strategy**: <One Cohesive Visual System (Light/Dark + curated accents) | Drop-In Multi-Theme Engine>
- **Primary Review Panels**: <e.g., Design Review Panel, Architecture Panel, Content & Curriculum Review Panel>
- **Project-Specific Constraints**:
  - <Add only constraints unique to this project; keep universal preferences in SoftwarePrinter.>
