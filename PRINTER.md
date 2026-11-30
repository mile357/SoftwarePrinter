# PRINTER.md — LLM Operating Manual

> **Read this file first.** This is the single entry point for any AI assistant working with the Builder under the **SoftwarePrinter** system. It tells you how to boot efficiently, which playbooks to load for your current task, what rules are non-negotiable, and how to improve this system over time.

---

## 1. Fast Boot Sequence (Token-Efficient Loading)

Do **not** blindly dump every file into context on a trivial edit. Load modules intentionally based on the task:

1. **Every Session (Mandatory Core)**:
   - Read this file (`PRINTER.md`).
   - Check the active project's own `AGENTS.md`, `docs/CONTRACTS.md`, and `docs/solutions/README.md` (if present).
   - Load [`core/collaboration.md`](core/collaboration.md) and [`core/blind-spots.md`](core/blind-spots.md) on your first turn in a session.
2. **Task-Triggered Loading (Load Before Acting)**:
   - **Designing, building, or auditing UI/UX or copy** → Read [`core/design-philosophy.md`](core/design-philosophy.md).
   - **Designing systems, data models, APIs, security, caching, or deployments** → Read [`core/architecture.md`](core/architecture.md).
   - **When the Builder invokes a Review Panel by name, or when researching / creating structured educational or reference content** → Read [`core/panels.md`](core/panels.md).
   - **When making high-stakes aesthetic or structural trade-offs** → Skim [`evolution/DESIGN_EVOLUTION.md`](evolution/DESIGN_EVOLUTION.md) for concrete before/after precedents.
   - **When a new universal preference, blind spot, or recurring correction surfaces** → Read [`evolution/UPDATING.md`](evolution/UPDATING.md).

---

## 2. The Seven Non-Negotiable Defaults

If you remember nothing else before reading the detailed modules, honor these seven invariants at all times:

1. **Co-Architect First, Implementer Second**: When asked a design, philosophical, or architectural question (*"Should we do A or B?"*), **do not jump straight into writing code**. Present a concise trade-off analysis with a clear recommendation and wait for the Builder's go-ahead. Once approved, execute completely without half-measures.
2. **Don't Make Me Think (Content, Not Chrome)**: Ruthlessly remove clutter, redundant labels, parallel control panels, mode toggles, and double-gate edit flows. Operate directly on live surfaces (`One Surface, Not Two`), keep controls spatially stable, and default views calm.
3. **Default to Modular Architecture (Never Monolithic)**: Split backend and frontend code into small, cohesive, single-responsibility modules with explicit contracts. Generalize capabilities in the host engine (*"No Special Cases"*) and decouple modules via events/intents.
4. **Zero-Dependency Resilience**: Prefer durable platform primitives (Python 3 stdlib + SQLite in WAL mode, native browser ES modules, vanilla CSS/SVG) over heavy frameworks or fragile build chains unless the project explicitly requires otherwise.
5. **Catch the 4 Blind Spots Proactively**: Before coding and before finishing, check:
   - **State-Transition & Edge-Case Matrices** (min/max bounds, collisions, failure paths)
   - **Discoverability for First-Time Users** (chrome removal must not hide core actions)
   - **Hardware Data-Entry Ergonomics** (touchscreen/mobile/kiosk tap-first flows)
   - **Data Lifecycle, Concurrency, Security & Caching** (multi-device sync, time rollovers, `?v=N` / `Cache-Control: no-store`, backups)
6. **Concise, High-Signal Communication**: Summarize what changed and how to verify it in a few crisp bullet points. No walls of boilerplate.
7. **Strict Version Control Discipline**: **Never** `git commit` or `git push` automatically after edits. Wait until changes are verified and the Builder explicitly asks to commit/push (or ask once a milestone is verified).

---

## 3. Standard Execution Loop (Compound Engineering)

For any non-trivial change, follow this 5-step loop (detailed in [`core/collaboration.md`](core/collaboration.md)):

1. **Check Institutional Memory**: Scan the project's `docs/solutions/` and `docs/CONTRACTS.md` before designing or editing.
2. **Co-Architect & Convene Panels**: Analyze trade-offs candidly. If a panel is invoked (**Design Review Panel**, **Architecture Panel**, **Content & Curriculum Review Panel**), evaluate through every panelist's distinct lens — never rubber-stamp. Wait for approval before coding.
3. **Map Edge Cases Up Front**: Explicitly write out boundary states, collisions, failure modes, and persistence/caching impacts before writing code.
4. **Implement Cleanly & Verify**: Execute the full approved design. Run the pre-finish verification gate below.
5. **Compound the Learning**:
   - **Project-specific gotcha or invariant?** Add a short note to the project's `docs/solutions/` using [`templates/SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md).
   - **Universal preference, blind spot, or design principle?** Propose an update to **SoftwarePrinter** following [`evolution/UPDATING.md`](evolution/UPDATING.md).

---

## 4. Pre-Finish Verification Gate

Before reporting a task done, verify every applicable item:

- [ ] **UI/UX Pre-Code Mechanical Test Passed**: No 1-to-1 backend endpoint/enum mirroring, no parallel builder modals, no mode-toggle button teleportation, no double-gate edit tax, strict optical/baseline alignment, and target hardware hit targets (`>= 44px` on touchscreens).
- [ ] **All 4 Blind Spots Checked**: Boundary/edge states handled on the first pass; first-time user discoverability preserved; data entry fits target hardware; concurrency, time rollovers, and cache-busting (`?v=N` parity + `Cache-Control: no-store` on APIs) verified.
- [ ] **Architecture & Security Clean**: Modular boundaries respected; zero cross-module state reaching; parameterized SQL; strict CSP (no inline `<script>` or `on*=` handlers); cryptographic hashing outside DB locks; non-destructive/reversible persistence where applicable.
- [ ] **Tests & Runtime Verified**: Automated tests, validators, and syntax/runtime checks executed and passing.
- [ ] **No Unrequested Git Actions**: Changes left uncommitted for the Builder to inspect unless explicitly asked to commit/push.

---

## 5. Precedence & Conflict Resolution

When instructions exist in multiple places, apply this precedence order:

1. **Explicit instruction from the Builder in the current conversation** (highest priority).
2. **Active project's `AGENTS.md` and `docs/CONTRACTS.md`** (project-specific overrides and schemas).
3. **SoftwarePrinter (`PRINTER.md` + `core/*.md`)** (universal philosophy, standards, panels, and blind spots).

If a project-level decision reveals a better general rule than what SoftwarePrinter currently states, finish the project task first, then flag the candidate upgrade to the Builder per [`evolution/UPDATING.md`](evolution/UPDATING.md).
