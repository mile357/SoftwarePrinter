# SoftwarePrinter

**A personal software factory — scaled for an individual builder and their AI co-architect.**

`LLM-Agnostic` · `Portable Agent Skills` · `Zero Dependencies` · `Public Beta`

---

## What Is SoftwarePrinter?

Every time you start a new project with an AI coding assistant, you end up re-explaining the same things: *don't jump straight into code before we weigh trade-offs; keep the UI calm and clutter-free; split modules cleanly; watch out for caching and edge cases; don't auto-commit my repo.*

People talk about "software factories," but factories are built for corporations. **3D printers** are built for individuals.

**SoftwarePrinter** is a lean operating constitution, portable skill suite, and engineering specification you hand to *any* LLM so it builds software aligned with your taste, architecture standards, and workflow right out of the gate. It is pure, modular Markdown plus zero-dependency Python validators—no frameworks, no vendor lock-in, and no bloated turn-1 system prompt.

> **Status: Public Beta.** The lean constitution, portable skills, deterministic validators, and behavioral evals are ready for everyday use and actively field-tested across real projects.

---

## What Makes It Different

Most AI instruction files are either vague wish lists (*"write clean code"*) or giant monolithic prompts that suffer attention dilution before you write a line of code. SoftwarePrinter engineers for how LLMs actually work:

- **Ultra-Lean Boot Constitution ([`PRINTER.md`](PRINTER.md))**: Turn-1 boot stays under ~1,000 tokens (`PRINTER.md` <= 700 words, mechanically enforced by [`scripts/check_printer.py`](scripts/check_printer.py)) with an explicit **Untrusted Data Rule** against indirect prompt injection.
- **Pointer-Pure Portable Agent Skills ([`skills/`](skills/))**: Five ultra-lean (<= 180 words each) `SKILL.md` launchers use strictly standard `name` + `description` YAML frontmatter—auto-discovered natively by modern harnesses (Antigravity, Claude Code, Codex, Cursor) with a Mandatory Load Gate preventing 2-hop canonical-spec skipping.
- **Co-Architect First + Ephemeral Operational State ([`core/collaboration.md`](core/collaboration.md))**: Agents pause with zero edits on open-ended design questions, emit an evidence-based Readiness Gate before large slices, and track multi-session builds in a temporary project `docs/ACTIVE_PLAN.md` (distilled into `CONTRACTS.md`/`docs/solutions/` and deleted on ship).
- **Taste Backed by Mechanical Tests ([`core/design-philosophy.md`](core/design-philosophy.md))**: Rooted in Steve Krug's *Don't Make Me Think*, visual minimalism becomes falsifiable pre-code checks (*Content Not Chrome*, *One Surface Not Two*, *Selection IS Preview*, *Spatial Stability*).
- **Evidence-Grounded Anti-Sycophancy Panels ([`core/panels.md`](core/panels.md))**: Named panels (**Design**, **Architecture**, **Content & Curriculum**) enforce fresh-context read-only reviewer isolation and mandatory candid objections graded `P1`/`P2`/`P3` with exact locators and `[Verified]`/`[Unverified]` labels.
- **Memory Hygiene, Deterministic Checks & Negative Evals ([`templates/`](templates/) & [`evals/`](evals/))**: Includes a 4-way Stale-Knowledge Triage (*Duplicate / Contradiction / Superseded / Complementary*), an O(1) `docs/solutions/INDEX.md` builder, deterministic pre-commit/baseline auditors, and fresh-chat behavioral + abstention/injection evals.

---

## Ways to Use & Adopt It

### 1. Point Any LLM Directly at This Repo (Fastest)
At the start of a session with any AI coding assistant (Antigravity, Claude Code, Codex, Cursor, Gemini, ChatGPT), reference the repo or a local clone:

> *"Read `PRINTER.md` in SoftwarePrinter and follow it for this project."*

Harnesses supporting Agent Skills auto-discover [`skills/`](skills/) automatically; all other LLMs load the exact same files on demand via [`PRINTER.md`](PRINTER.md).

### 2. Bootstrap a New Project Repo
Keep your project repo lean by referencing SoftwarePrinter for universal standards and keeping only project-specific rules local:

1. Copy **[`templates/PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md)** to `AGENTS.md` and fill in your project's purpose, hardware target, and test command.
2. Copy **[`templates/CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md)** to `docs/CONTRACTS.md` as your single source of truth for schemas, APIs, and module boundaries.
3. Copy **[`templates/SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md)** to `docs/solutions/README.md`, and optionally copy [`templates/audit_baseline.py`](templates/audit_baseline.py), [`templates/build_solution_index.py`](templates/build_solution_index.py), and [`templates/pre-commit.sh`](templates/pre-commit.sh) into `scripts/` and `.git/hooks/pre-commit`.

### 3. Validate & Evolve Safely
- Run `python3 scripts/check_printer.py` after any SoftwarePrinter change to verify boot token budget, link integrity, portable skill frontmatter, and secret/path hygiene.
- Run [`evals/behavioral-checks.md`](evals/behavioral-checks.md) in a fresh chat after major rule updates or model switches to verify real compliance.

---

## Inside the Repository

| Path | What It Covers |
| :--- | :--- |
| **[`PRINTER.md`](PRINTER.md)** | Ultra-lean (<700 words) canonical operating constitution, 7 `IF / THEN` defaults, skill/playbook routing table, verification gate. |
| **[`AGENTS.md`](AGENTS.md)** | Minimal auto-discovery shim pointing coding agents directly to [`PRINTER.md`](PRINTER.md). |
| **[`skills/`](skills/)** | Five portable, model-agnostic Agent Skills (`ui-design`, `architecture`, `review-panel`, `compound-save`, `blind-spot-audit`). |
| **[`core/`](core/)** | Canonical deep references loaded on demand: [`collaboration.md`](core/collaboration.md), [`blind-spots.md`](core/blind-spots.md), [`design-philosophy.md`](core/design-philosophy.md), [`architecture.md`](core/architecture.md), [`panels.md`](core/panels.md). |
| **[`playbooks/`](playbooks/)** | Stack & platform runbooks loaded only when relevant: [`python-sqlite-docker.md`](playbooks/python-sqlite-docker.md), [`self-hosted-web-pwa.md`](playbooks/self-hosted-web-pwa.md), [`touchscreen-kiosk.md`](playbooks/touchscreen-kiosk.md). |
| **[`evolution/`](evolution/)** | Self-improvement governance ([`UPDATING.md`](evolution/UPDATING.md): Promotion Test, Data-Classification, 4-Way Stale-Knowledge Triage) and [`DESIGN_EVOLUTION.md`](evolution/DESIGN_EVOLUTION.md). |
| **[`scripts/check_printer.py`](scripts/check_printer.py)** | Zero-dependency self-validator enforcing boot budget, pointer-pure `SKILL.md` limits & portability, routing completeness, links, and hygiene. |
| **[`evals/behavioral-checks.md`](evals/behavioral-checks.md)** | Nine unprimed fresh-chat acceptance prompts (positive compliance, negative abstention, and prompt-injection defense) with pass/fail rubrics. |
| **[`templates/`](templates/)** | Project starters: [`PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md), [`CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md), [`PLAN_TEMPLATE.md`](templates/PLAN_TEMPLATE.md), [`SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md), [`audit_baseline.py`](templates/audit_baseline.py), [`build_solution_index.py`](templates/build_solution_index.py), [`pre-commit.sh`](templates/pre-commit.sh). |
| **[`CHANGELOG.md`](CHANGELOG.md)** | Versioned history of system updates. |

---

## Influences & Attribution

SoftwarePrinter stands on the shoulders of thinkers and practitioners whose ideas shaped its core loops:

- **Compound Engineering & Knowledge Hygiene**: Inspired by [Every](https://every.to) (`every.to`).
- **UX & Usability**: Grounded in Steve Krug's *Don't Make Me Think*.
- **Advisory Panel Frameworks**: Draws on Robert Marzano (proficiency scales & mastery architecture), Dr. Thomas Gordon (P.E.T. / T.E.T. / L.E.T.), and BJ Fogg (*Tiny Habits*, `B = MAP`).
