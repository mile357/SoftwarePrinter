# AGENTS.md — <Project Name>

> **Global Operating System**: This project follows **[SoftwarePrinter](https://github.com/mile357/SoftwarePrinter)** (read `PRINTER.md` first, then load `core/collaboration.md`, `core/blind-spots.md`, and task-relevant `core/*.md` / `playbooks/*.md` files).
>
> This file contains **only project-specific rules, paths, and verification gates** that extend or specialize SoftwarePrinter.

---

## 1. Project Overview & Target Hardware

- **Purpose**: <1–2 sentence description of what this app is — and explicitly what it is NOT.>
- **Target Form Factor(s)**: <e.g., Desktop + Tablet + Wall Touchscreen / Phone Companion / CLI>
- **Primary Audience**: <e.g., Household / Team / Learners ages 8–18 / Solo Builder>

---

## 2. Project-Specific Sources of Truth

- **Architecture & Contracts**: [`docs/CONTRACTS.md`](docs/CONTRACTS.md)
- **Institutional Memory**: [`docs/solutions/README.md`](docs/solutions/README.md) *(scan before non-trivial changes; add a note after non-obvious fixes)*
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

# Additional project-specific validators (if any)
# python3 scripts/validate_...
```

- **Asset Cache-Busting Files** *(if applicable — keep `?v=N` in sync across all of these)*:
  - `<e.g., public/index.html, public/theme-boot.js, public/theme-engine.js, public/sw.js>`

---

## 4. Project-Specific Overrides or Active Panels

- **Visual System Strategy**: <One Cohesive Visual System (Light/Dark + curated accents) | Drop-In Multi-Theme Engine>
- **Primary Review Panels**: <e.g., Design Review Panel, Architecture Panel, Content & Curriculum Review Panel>
- **Project-Specific Constraints**:
  - <Add only constraints unique to this project; keep universal preferences in SoftwarePrinter.>
