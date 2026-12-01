# Evolving SoftwarePrinter (Self-Improvement Protocol)

> **Purpose**: SoftwarePrinter is a living system, not a frozen manifesto. This document instructs both the Agent and the Builder on **when** and **how** to update SoftwarePrinter so every future project benefits from lessons learned in the current one — without bloating the system or polluting it with one-off project trivia.

---

## 1. When an Agent Should Propose an Update

Proactively suggest a SoftwarePrinter update to the Builder (after finishing the current project task) whenever **any** of these triggers occur:

1. **Repeated Preference or Correction**: The Builder corrects the Agent on a UI, wording, workflow, or architectural choice that would clearly apply to *future* projects (e.g., *"Never swap text buttons for icons in the same spot on a mode toggle"*).
2. **New Blind Spot or Failure Mode**: A subtle bug, concurrency race, CSS/SVG trap, or usability gap surfaces that is *not* project-specific and would recur across apps.
3. **Panel Refinement**: The Builder adds a new domain expert, adjusts a panelist's focus, or creates a new reusable Review Panel.
4. **Stack or Deployment Shift**: The Builder's default tech stack, security baseline, or self-hosting toolchain evolves (e.g., adopting a new standard deployment pattern or browser primitive).
5. **Rule Conflict or Obsolescence**: An existing rule in SoftwarePrinter causes friction in practice and needs sharpening, scoping, or retirement.

---

## 2. The Promotion Test: Project-Local vs. SoftwarePrinter

Before proposing an edit to SoftwarePrinter, run this 2-question filter:

| Question | If YES → | If NO → |
| :--- | :--- | :--- |
| Does this apply to **at least 2 different kinds of projects** the Builder might create? | Candidate for **SoftwarePrinter**. | Keep in the **active project's** `AGENTS.md`, `docs/CONTRACTS.md`, or `docs/solutions/`. |
| Is it a **universal principle, collaboration rule, panel lens, or cross-stack blind spot**? | Place in **`core/*.md`** (keep concise; link out for stack details). | Place in a **stack/platform runbook under `playbooks/*.md`** so unrelated projects don't burn attention budget on it. |

**Single Source of Truth Rule**: Never duplicate the full implementation spec of a rule in both `core/blind-spots.md` and `core/architecture.md` or `playbooks/*.md`. Put the detailed rule in one canonical place and add only a 1-line trigger pointer in `core/blind-spots.md`.

---

## 3. How to Propose & Apply an Update

Follow the exact same **Co-Architect First** and **Version Control Discipline** used in every project:

1. **Never Mutate Silently**: Never edit or push to SoftwarePrinter behind the scenes without the Builder's approval.
2. **Propose a Crisp Diff Summary**:
   - State **what triggered** the update (the concrete pain point or insight).
   - Identify the **exact target file and section** in SoftwarePrinter (`core/design-philosophy.md`, `core/blind-spots.md`, `core/architecture.md`, `core/panels.md`, etc.).
   - Show the **concise rule** to add, refine, or replace — and note if any older rule should be pruned or superseded.
3. **Keep It Generic & Portable**:
   - Use generic role names (**Builder**, **Agent**, **User**, **Guide**, **Team**). Never hard-code personal names or machine-specific paths (`/Users/...`).
   - Use concrete examples only to illustrate a universal pattern, framed generically.
4. **Keep Context Lean (Anti-Bloat Rule)**:
   - Prefer **sharpening or replacing** an existing bullet over appending redundant paragraphs.
   - Keep `PRINTER.md` compact enough to serve as a fast boot index; place detailed checklists and nuances in `core/*.md`.
   - If a lesson represents a major philosophical shift (e.g., moving from multi-theme novelty to one cohesive visual system), add a short entry to [`DESIGN_EVOLUTION.md`](DESIGN_EVOLUTION.md) explaining the *before → after → why*.
5. **Update `CHANGELOG.md`**:
   - Log every meaningful change in [`../CHANGELOG.md`](../CHANGELOG.md) with the date, affected files, and a one-line summary of *what changed and why*.
6. **Wait for Commit/Push Approval**:
   - After applying approved edits locally, summarize the diff and ask the Builder before committing or pushing to GitHub.

---

## 4. Handling Conflicts Between Old and New Preferences

- **Newer, battle-tested preferences supersede older ones.** Do not keep contradictory rules side by side.
- If a preference is **context-dependent** rather than obsolete (for example: *20 swappable themes for an ambient kitchen wall display* vs. *1 cohesive visual system for a focused learning app*), explicitly state the **context trigger** so future LLMs pick the right pattern automatically.
- Archive the reasoning for major pivots in [`DESIGN_EVOLUTION.md`](DESIGN_EVOLUTION.md) so future LLMs don't accidentally revert a hard-won refinement.

---

## 5. Periodic Pruning & Hygiene

Every few projects (or when `core/*.md` grows dense), ask the Builder if they want a quick **SoftwarePrinter Hygiene Pass**:
- Merge overlapping bullets across `PRINTER.md` and `core/*.md`.
- Remove rules that modern tooling or stack changes have made obsolete.
- Verify `templates/PROJECT_AGENTS.md` still matches `PRINTER.md`'s boot sequence and file paths.
