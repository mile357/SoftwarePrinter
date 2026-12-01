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

**Single Source of Truth Rule**: Never duplicate full rule specs across `PRINTER.md`, `skills/*/SKILL.md`, `core/*.md`, or `playbooks/*.md`. Put the detailed rule in one canonical place and link to it with a 1-line trigger pointer.

### Data-Classification & Privacy Boundaries
Before writing to SoftwarePrinter or any project's `docs/solutions/`, verify that **none** of the following appear in text, examples, paths, or commit messages:
- Credentials, API keys, tokens, session cookies, or private SSH/TLS material.
- Private LAN topologies, internal hostnames, private IP addresses, or unredacted personal URLs.
- Personal names, machine-specific filesystem paths (e.g., home-directory user paths), or sensitive employer, business, or family records.

---

## 3. How to Propose & Apply an Update

Follow the exact same **Co-Architect First** and **Version Control Discipline** used in every project:

1. **Never Mutate Silently**: Never edit or push to SoftwarePrinter behind the scenes without the Builder's approval.
2. **Run Stale-Knowledge Triage First**: Check existing `PRINTER.md`, `skills/`, `core/`, and `playbooks/` entries using the 4-way table in Section 4 below before proposing a new rule.
3. **Propose a Crisp Diff Summary**:
   - State **what triggered** the update (the concrete pain point or insight).
   - Identify the **exact target file and section** in SoftwarePrinter (`PRINTER.md`, `skills/*/SKILL.md`, `core/*.md`, `playbooks/*.md`, etc.).
   - Show the **concise rule** to add, refine, or replace — and note if any older rule should be pruned or superseded.
4. **Keep It Generic & Portable**:
   - Use generic role names (**Builder**, **Agent**, **User**, **Guide**, **Team**). Respect the Data-Classification boundaries above.
   - Use concrete examples only to illustrate a universal pattern, framed generically.
5. **Keep Context Lean (Token Budget Rule)**:
   - Prefer **sharpening or replacing** an existing bullet over appending redundant paragraphs.
   - Keep `PRINTER.md` under **700 words** (enforced by `python3 scripts/check_printer.py`); place detailed checklists in `core/*.md` and `playbooks/*.md`.
   - If a lesson represents a major philosophical shift, add a short entry to [`DESIGN_EVOLUTION.md`](DESIGN_EVOLUTION.md) explaining the *before → after → why*.
6. **Verify Mechanically & Behaviorally**:
   - Run `python3 scripts/check_printer.py` to validate boot budget, links, skill frontmatter, and secret/path hygiene.
   - For changes to core rules or routing, run the relevant unprimed test prompt(s) in [`../evals/behavioral-checks.md`](../evals/behavioral-checks.md) in a fresh chat to prove the instruction works in practice.
7. **Update `CHANGELOG.md` & Wait for Commit Approval**:
   - Log meaningful changes in [`../CHANGELOG.md`](../CHANGELOG.md), summarize the diff, and wait for the Builder before committing or pushing.

---

## 4. Stale-Knowledge Triage & Conflict Resolution

Before saving a solution note or proposing a SoftwarePrinter update, classify how the candidate relates to existing guidance:

| Relationship | What to Look For | Required Action |
| :--- | :--- | :--- |
| **Duplicate** | Same practical takeaway for the same scope | Skip creating a new rule/note; link or sharpen the existing one if wording is unclear. |
| **Contradiction** | Incompatible guidance under the same conditions | Quote both, cite evidence for why the newer pattern wins, and replace or explicitly scope with context triggers. Never keep contradictory rules side by side. |
| **Superseded** | Newer, battle-tested rule or modern tooling replaces older guidance | Update the canonical file in place (or mark the old note `Status: superseded` with a pointer to the replacement); log major pivots in [`DESIGN_EVOLUTION.md`](DESIGN_EVOLUTION.md). |
| **Complementary** | Distinct scope, stack, or use case that coexists cleanly | Keep both in their proper layer (`core/` vs. `playbooks/` vs. project `docs/solutions/`) and cross-link only if it aids retrieval. |

- If a preference is **context-dependent** rather than obsolete (e.g., *multi-theme ambient display* vs. *one cohesive visual system for focused learning*), state the explicit **context trigger** so future LLMs pick the right pattern automatically.

---

## 5. Periodic Pruning & Hygiene

Every few projects (or when `scripts/check_printer.py` flags budget growth), ask the Builder if they want a quick **SoftwarePrinter Hygiene Pass**:
- Merge overlapping bullets across `PRINTER.md`, `skills/`, and `core/*.md`.
- Remove rules that modern tooling or stack changes have made obsolete.
- Verify `templates/PROJECT_AGENTS.md` still matches `PRINTER.md`'s boot sequence and file paths, and re-run [`../evals/behavioral-checks.md`](../evals/behavioral-checks.md) after major model upgrades.
