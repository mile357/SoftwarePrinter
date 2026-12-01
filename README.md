# SoftwarePrinter

**A personal software factory — scaled for an individual builder and their AI co-architect.**

`LLM-Agnostic` · `Pure Markdown` · `Zero Dependencies` · `Public Beta`

---

## What Is SoftwarePrinter?

Every time you start a new project with an AI coding assistant, you end up re-explaining the same things: *don't jump straight into code before we weigh trade-offs; keep the UI calm and clutter-free; split modules cleanly; watch out for caching and edge cases; don't auto-commit my repo.*

People talk about "software factories," but factories are built for corporations. **3D printers** are built for individuals.

**SoftwarePrinter** is a living operating manual, design philosophy, and engineering specification you hand to *any* LLM at the start of a session so it builds software aligned with your taste, architecture standards, and workflow right out of the gate. It is pure, modular Markdown — no frameworks, no vendor lock-in, and no giant monolithic system prompt to paste into every chat.

> **Status: Public Beta.** The core system, review panels, and project templates are ready for everyday use. We're actively field-testing it on real projects and refining it as new edge cases surface.

---

## What Makes It Different

Most AI instruction files are either vague wish lists (*"write clean code"*) or brittle tool-specific configs. SoftwarePrinter treats AI pair programming as a repeatable craft:

- **Progressive Loading for LLMs ([`PRINTER.md`](PRINTER.md))**: Instead of dumping thousands of words into every prompt, agents read one compact boot file and load only the specific playbook needed for the current task (UI design, architecture, panels, or self-improvement).
- **Co-Architect First, Implementer Second ([`core/collaboration.md`](core/collaboration.md))**: Agents don't reflexively start writing code when you ask a design question. They lay out trade-offs, give a candid recommendation, map edge cases up front, and execute cleanly once you approve.
- **Taste Backed by Mechanical Tests ([`core/design-philosophy.md`](core/design-philosophy.md))**: Rooted in Steve Krug's *Don't Make Me Think*, visual minimalism is translated into concrete pre-code checks — *Content, Not Chrome*, *One Surface, Not Two*, *Selection IS Preview*, *Spatial Stability*, and *Zero Double-Gate Tax*.
- **Explicit Blind-Spot Guardrails ([`core/blind-spots.md`](core/blind-spots.md))**: Clearly separates what the human builder brings (vision, minimalism, product scope) from the four failure modes the AI must proactively catch before coding (boundary state matrices, first-time discoverability, real-hardware data entry, and multi-device lifecycle/caching).
- **Named Advisory Review Panels ([`core/panels.md`](core/panels.md))**: Stress-test non-trivial decisions by invoking a candid, multi-lens panel by name — **Design Review Panel**, **Architecture Panel**, or **Content & Curriculum Review Panel** — before writing a line of code.
- **Built to Compound & Self-Improve ([`evolution/UPDATING.md`](evolution/UPDATING.md))**: Inspired by [Every](https://every.to)'s *Compound Engineering*, project-specific gotchas live in each repo's `docs/solutions/`, while universal lessons get promoted back into SoftwarePrinter so every project starts smarter than the last.

---

## How It Was Created

SoftwarePrinter wasn't written as abstract theory. It was extracted from the real git histories, design pivots, code reviews, and `docs/solutions/` notes of multiple self-hosted, zero-dependency applications built through iterative human + AI pair programming — from a wall-mounted household touchscreen dashboard to a self-hosted life-skills mastery platform.

Instead of copying and pasting evolving preference files from one project to the next, every recurring design correction, architectural invariant, and panel rubric was distilled into a single generic, reusable system — complete with a before-and-after **[Design Evolution Log](evolution/DESIGN_EVOLUTION.md)** so future LLMs learn the *reasoning* behind each rule, not just the checklist.

---

## Ways to Use & Adopt It

### 1. Point Any LLM Directly at This Repo (Fastest)
At the start of a session with any AI coding assistant (Claude, Gemini, Codex, Cursor, Antigravity, etc.), reference the GitHub URL or a local clone:

> *"Read `PRINTER.md` in SoftwarePrinter and follow it for this project."*

The agent will boot from [`PRINTER.md`](PRINTER.md), honor the seven non-negotiable defaults, and pull in `core/*.md` only as needed.

### 2. Bootstrap a New Project Repo
Keep your project repo lean by referencing SoftwarePrinter for universal standards and keeping only project-specific rules local:

1. Copy **[`templates/PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md)** into your repo root as `AGENTS.md` and fill in your project's purpose, hardware target, and test command.
2. Copy **[`templates/CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md)** to `docs/CONTRACTS.md` as your single source of truth for schemas, APIs, and module boundaries.
3. Copy **[`templates/SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md)** to `docs/solutions/README.md` to capture project-local gotchas as you build.

### 3. Fork It Into Your Own Personal Software Printer
Every file uses generic roles (**Builder** and **Agent**) with zero personal names or machine paths. Fork this repository to make it yours:
- Swap the default zero-dependency stack in [`core/architecture.md`](core/architecture.md) for your preferred stack (Go, Rust, TypeScript, Rails, etc.).
- Tune [`core/blind-spots.md`](core/blind-spots.md) to the specific mistakes *you* tend to overlook.
- Add or customize panelists in [`core/panels.md`](core/panels.md) for your domain.
- Use [`evolution/UPDATING.md`](evolution/UPDATING.md) so your AI assistants help you refine your printer over time.

---

## Inside the Repository

| Path | What It Covers |
| :--- | :--- |
| **[`PRINTER.md`](PRINTER.md)** | Canonical LLM entry point: boot sequence, routing table, `IF / THEN` defaults, verification gate. |
| **[`AGENTS.md`](AGENTS.md)** | Auto-discovery shim for coding agents that automatically load `AGENTS.md`. |
| **[`core/collaboration.md`](core/collaboration.md)** | Builder vs. Agent ownership, Co-Architect Output Contract, Compound Engineering loop, long-session compaction hygiene, Git discipline. |
| **[`core/blind-spots.md`](core/blind-spots.md)** | Trigger checklists for boundary matrices, discoverability, hardware ergonomics, and concurrency/caching. |
| **[`core/design-philosophy.md`](core/design-philosophy.md)** | Steve Krug UX spine, Content Not Chrome, Direct Manipulation tests, spatial stability, progressive disclosure, visual systems, copy. |
| **[`core/architecture.md`](core/architecture.md)** | Universal principles: modular-by-default, uniform abstractions, drop-in contracts, zero-dependency craft, reversible persistence, testing. |
| **[`core/panels.md`](core/panels.md)** | Named Advisory Review Panels (Design, Architecture, Content & Curriculum), Fresh-Context Adversarial Review, Anti-Sycophancy Output Contract, Fresh-Eyes Audits. |
| **[`playbooks/`](playbooks/)** | Stack & platform runbooks loaded only when relevant: [`python-sqlite-docker.md`](playbooks/python-sqlite-docker.md), [`self-hosted-web-pwa.md`](playbooks/self-hosted-web-pwa.md), [`touchscreen-kiosk.md`](playbooks/touchscreen-kiosk.md). |
| **[`evolution/UPDATING.md`](evolution/UPDATING.md)** | Self-improvement governance: when and how to promote lessons to `core/` vs. `playbooks/`, resolve conflicts, and prevent bloat. |
| **[`evolution/DESIGN_EVOLUTION.md`](evolution/DESIGN_EVOLUTION.md)** | Real before/after case studies showing how these preferences evolved in practice. |
| **[`templates/`](templates/)** | Drop-in starters: [`PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md), [`CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md), [`SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md), [`audit_baseline.py`](templates/audit_baseline.py). |
| **[`CHANGELOG.md`](CHANGELOG.md)** | Versioned history of system updates. |

---

## Influences & Attribution

SoftwarePrinter stands on the shoulders of thinkers and practitioners whose ideas shaped its core loops:

- **Compound Engineering**: Inspired by [Every](https://every.to) (`every.to`).
- **UX & Usability**: Grounded in Steve Krug's *Don't Make Me Think*.
- **Advisory Panel Frameworks**: Draws on Robert Marzano (proficiency scales & mastery architecture), Dr. Thomas Gordon (P.E.T. / T.E.T. / L.E.T.), and BJ Fogg (*Tiny Habits*, `B = MAP`).
