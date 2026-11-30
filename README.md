# SoftwarePrinter

**A personal software factory — scaled for an individual builder and their AI co-architect.**

Industrial factories are built for corporations. **3D printers** are built for individuals. **SoftwarePrinter** is a living operating manual, design philosophy, and engineering specification that lets any Large Language Model (LLM) produce software aligned with the Builder's taste, architecture standards, and collaboration workflow right out of the gate — without re-explaining preferences on every new project.

---

## Core Philosophy in One Minute

1. **Don't Make Me Think** *(Steve Krug)* — Interfaces should be self-evident, scannable, calm, and spatially stable. Content, not chrome. Direct manipulation over parallel control panels.
2. **Co-Architect First, Implementer Second** — Think before coding. Lay out clear trade-offs, invoke domain review panels for non-trivial decisions, map edge cases up front, and execute cleanly once approved.
3. **Zero-Dependency, Modular Craft** — Favor durable platform primitives (e.g., Python 3 stdlib + SQLite, native ES modules, vanilla CSS/SVG) organized into small, decoupled, drop-in modules that still run untouched five years from now.
4. **Compound Engineering** *(inspired by [Every](https://every.to))* — Every non-obvious bug, invariant, or UX lesson is captured back into institutional memory (`docs/solutions/` locally, or promoted here when universal) so every project starts smarter than the last.
5. **Respect the Human & the Hardware** — Build for real devices (wall touchscreens, phones, laptops, offline paper) and real people (plain language, intrinsic motivation, non-destructive persistence, zero accidental traps).

---

## How to Use SoftwarePrinter

### For an LLM / AI Coding Assistant
Start by reading **[`PRINTER.md`](PRINTER.md)**. It is the canonical entry point with a fast boot sequence, routing table, non-negotiable defaults, and instructions for loading only the modules relevant to the current task.

### For a Human Starting a New Project
1. Point your AI assistant to this repository (local path or GitHub URL) and say:
   > *"Read `PRINTER.md` in SoftwarePrinter and follow it for this project."*
2. Copy **[`templates/PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md)** into your new project's root as `AGENTS.md` and fill in only the project-specific details.
3. Create `docs/CONTRACTS.md` (from **[`templates/CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md)**) and `docs/solutions/README.md` (from **[`templates/SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md)**) to hold project-local truth and institutional memory.

### For Anyone Forking SoftwarePrinter
All documents use generic roles (**Builder** and **Agent**) so you can fork this repository and tailor it to your own taste, stack, and panels.

---

## Repository Map

| Path | Purpose | When an LLM Should Read It |
| :--- | :--- | :--- |
| **[`PRINTER.md`](PRINTER.md)** | **Canonical LLM Entry Point** — boot protocol, routing table, golden rules, verification gate. | **Always** (start of every session). |
| **[`core/collaboration.md`](core/collaboration.md)** | Collaboration contract: Co-Architect First, Compound Engineering loop, Builder strengths vs. AI ownership, communication & Git discipline. | **Always** (session start / planning). |
| **[`core/blind-spots.md`](core/blind-spots.md)** | The 4 proactive blind-spot checklists the AI must catch before and during implementation. | **Always** before designing, coding, or reviewing. |
| **[`core/design-philosophy.md`](core/design-philosophy.md)** | Complete UI/UX system rooted in Steve Krug's *Don't Make Me Think*: Content Not Chrome, Direct Manipulation, Spatial Stability, Progressive Disclosure, Visual Systems, and Copy. | Whenever designing, modifying, or auditing UI/UX. |
| **[`core/architecture.md`](core/architecture.md)** | Software architecture standards: modular-by-default, uniform abstractions, drop-in contracts, zero-dependency stack, persistence, security, caching, testing, and deployment. | Whenever designing systems, APIs, schemas, backends, or deployments. |
| **[`core/panels.md`](core/panels.md)** | Named **Advisory Review Panels** (Design, Architecture, Content & Curriculum) plus Research & Fresh-Eyes Audit protocols. | Whenever a panel is invoked by name, or during major design/research/content decisions. |
| **[`evolution/UPDATING.md`](evolution/UPDATING.md)** | Self-improvement protocol: how and when to propose, promote, prune, and version updates to SoftwarePrinter. | Whenever a new universal preference, failure mode, or design lesson emerges. |
| **[`evolution/DESIGN_EVOLUTION.md`](evolution/DESIGN_EVOLUTION.md)** | Case-study lineage of real before/after shifts that shaped these rules — teaches *taste*, not just checklists. | During deep UI/architecture design or onboarding to the Builder's taste. |
| **[`templates/`](templates/)** | Ready-to-use starters: [`PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md), [`CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md), [`SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md). | When bootstrapping a new repository or logging a solution note. |
| **[`CHANGELOG.md`](CHANGELOG.md)** | Versioned record of how this system has evolved over time. | When updating SoftwarePrinter. |

---

## Influences & Attribution

- **Compound Engineering**: Inspired by [Every](https://every.to) (`every.to`).
- **UX & Usability**: Heavily influenced by Steve Krug's *Don't Make Me Think*.
- **Advisory Review Frameworks**: Draws on Robert Marzano (proficiency scales), Dr. Thomas Gordon (P.E.T. / T.E.T. / L.E.T.), and BJ Fogg (*Tiny Habits*, `B = MAP`).
