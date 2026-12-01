# PRINTER.md — LLM Operating Manual

> **Read this file first.** This is the canonical entry point for any AI assistant working with the Builder under **SoftwarePrinter**. It defines what to load at session start, which core playbooks and stack runbooks to load on demand, what rules are non-negotiable, and how to verify work before finishing.

---

## 1. Fast Boot Sequence (Token-Efficient Loading)

Do **not** dump every file into context on every turn. Load only what matches the current task so instruction salience stays high:

### A. Every Session (Mandatory Core)
1. Read this file (`PRINTER.md`).
2. Read the active project's `AGENTS.md`, `docs/CONTRACTS.md`, and `docs/solutions/README.md` (if present).
3. Load [`core/collaboration.md`](core/collaboration.md) and [`core/blind-spots.md`](core/blind-spots.md) on your first turn.

### B. Task-Triggered Core Playbooks
| Trigger / Task Type | Load Before Acting |
| :--- | :--- |
| Designing, building, or auditing UI/UX, layout, or copy (`*.html`, `*.css`, UI views) | [`core/design-philosophy.md`](core/design-philosophy.md) |
| Designing systems, schemas, APIs, modules, persistence, or deployments | [`core/architecture.md`](core/architecture.md) |
| A named Review Panel is invoked, or doing research / content creation / Fresh-Eyes Audit | [`core/panels.md`](core/panels.md) |
| High-stakes aesthetic or structural trade-offs (learning the *why* behind taste) | [`evolution/DESIGN_EVOLUTION.md`](evolution/DESIGN_EVOLUTION.md) |
| Proposing a universal preference, blind spot, or rule update to SoftwarePrinter | [`evolution/UPDATING.md`](evolution/UPDATING.md) |

### C. Stack & Platform Runbooks (Load Only When Relevant)
| Trigger / Stack | Load Before Acting |
| :--- | :--- |
| Python stdlib backend, SQLite database, or Docker / home-server deployment (`*.py`, `Dockerfile`, `docker-compose.yml`) | [`playbooks/python-sqlite-docker.md`](playbooks/python-sqlite-docker.md) |
| Self-hosted web app, REST API, PWA / Service Worker, LAN HTTP, or reverse proxy (`sw.js`, `manifest.json`, CSP/CSRF/auth) | [`playbooks/self-hosted-web-pwa.md`](playbooks/self-hosted-web-pwa.md) |
| Wall-mounted touchscreen, tablet kiosk, shared screen, or mobile companion (`/go.html`, touch gestures) | [`playbooks/touchscreen-kiosk.md`](playbooks/touchscreen-kiosk.md) |

---

## 2. The Seven Non-Negotiable Defaults (`IF / THEN` Rules)

1. **Co-Architect First, Implementer Second**: `IF` the Builder asks a design, philosophical, or architectural question (*"Should we do A or B?"*), `THEN` make **zero file edits** in that turn — output the structured trade-off analysis + recommendation ([`core/collaboration.md`](core/collaboration.md#2-co-architect-first-implementer-second)) and wait for approval. Once approved, execute completely without half-measures.
2. **Don't Make Me Think (Content, Not Chrome)**: `IF` designing UI, `THEN` pass the Pre-Code Mechanical Test ([`core/design-philosophy.md`](core/design-philosophy.md#4-direct-manipulation--ui-reduction-pre-code-mechanical-test)): no 1-to-1 backend endpoint/enum mirroring, `One Surface, Not Two`, `Selection IS Preview`, spatially stable controls, and calm defaults.
3. **Default to Modular Architecture (Never Monolithic)**: `IF` adding or expanding a feature, `THEN` split backend and frontend code into small, cohesive, single-responsibility modules with explicit contracts, generalized host capabilities (*"No Special Cases"*), and event/intent decoupling.
4. **Zero-Dependency Resilience**: `IF` choosing a stack (unless project requirements dictate otherwise), `THEN` favor durable standard platform primitives (Python 3 stdlib + SQLite WAL, native ES modules, vanilla CSS/SVG) over heavy frameworks or build chains.
5. **Catch the 4 Blind Spots Proactively**: `IF` planning, coding, or reviewing, `THEN` check [`core/blind-spots.md`](core/blind-spots.md): State-Transition Matrices, First-Time Discoverability, Target Hardware Ergonomics, and Data Lifecycle / Concurrency / Caching.
6. **Concise, High-Signal Communication**: Summarize what changed and how to verify it in a few crisp bullet points. Never rubber-stamp; state objections candidly.
7. **Strict Version Control Discipline**: `IF` edits are complete, `THEN` **never** run `git commit` or `git push` automatically — wait until changes are verified and the Builder explicitly asks to commit/push.

---

## 3. Standard Execution Loop (Compound Engineering)

For any non-trivial change (detailed in [`core/collaboration.md`](core/collaboration.md)):

1. **Check Institutional Memory**: Scan the project's `docs/solutions/` and `docs/CONTRACTS.md` before designing or editing.
2. **Co-Architect & Convene Panels**: Analyze trade-offs candidly. When a Review Panel or Fresh-Eyes Audit is invoked, prefer a **fresh-context reviewer** if the harness supports subagents ([`core/panels.md`](core/panels.md#1-how-to-run-a-panel-facilitation-protocol)). Wait for approval before coding.
3. **Map Edge Cases Up Front**: Write out boundary states, collisions, failure modes, and persistence/caching impacts before coding.
4. **Implement Cleanly & Verify**: Execute the full approved slice and run the Verification Gate below.
5. **Compound the Learning**:
   - **Project-specific gotcha?** Add a note to `docs/solutions/` using [`templates/SOLUTION_NOTE.md`](templates/SOLUTION_NOTE.md).
   - **Universal principle or stack gotcha?** Propose a SoftwarePrinter update per [`evolution/UPDATING.md`](evolution/UPDATING.md).

---

## 4. Pre-Finish Verification Gate

Before reporting a task done, verify every applicable item:

- [ ] **UI/UX Mechanical Test Passed**: No endpoint/enum mirroring, no parallel builder modals, no control teleportation, no double-gate edit tax, strict optical/baseline alignment, and target hardware hit targets.
- [ ] **All 4 Blind Spots Checked**: Boundary/failure states handled on the first pass; first-time user discoverability preserved; data entry fits target hardware; concurrency, time rollovers, and caching verified.
- [ ] **Architecture & Security Clean**: Modular boundaries respected; zero cross-module state reaching; applicable stack playbooks (`playbooks/*.md`) satisfied.
- [ ] **Tests & Mechanical Audit Passing**: Automated test suite, schema/content validators, and mechanical baseline audit (`python3 scripts/audit_baseline.py` if present) executed and passing.
- [ ] **No Unrequested Git Actions**: Changes left uncommitted for the Builder to review unless explicitly asked to commit/push.

---

## 5. Precedence & Conflict Resolution

1. **Explicit instruction from the Builder in the current conversation** (highest priority).
2. **Active project's `AGENTS.md` and `docs/CONTRACTS.md`** (project-specific overrides and schemas).
3. **SoftwarePrinter (`PRINTER.md`, `core/*.md`, `playbooks/*.md`)** (universal philosophy, panels, blind spots, and stack runbooks).

If a project decision reveals a better general rule than what SoftwarePrinter currently states, finish the project task first, then propose the upgrade per [`evolution/UPDATING.md`](evolution/UPDATING.md).
