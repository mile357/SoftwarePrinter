# Changelog

All notable updates to **SoftwarePrinter** are documented here.
See [`evolution/UPDATING.md`](evolution/UPDATING.md) for how to propose and record new improvements.

---

## [1.1.0] — 2026-11-30

### Added
- **`playbooks/`**: Extracted stack- and platform-specific implementation runbooks ([`python-sqlite-docker.md`](playbooks/python-sqlite-docker.md), [`self-hosted-web-pwa.md`](playbooks/self-hosted-web-pwa.md), [`touchscreen-kiosk.md`](playbooks/touchscreen-kiosk.md)) loaded on demand via [`PRINTER.md`](PRINTER.md) so non-web or non-Python projects don't suffer instruction salience dilution.
- **`AGENTS.md`**: Added root auto-discovery shim pointing coding agents directly to [`PRINTER.md`](PRINTER.md).
- **`templates/audit_baseline.py`**: Added zero-dependency mechanical auditor checking strict CSP (`<script>`/`on*=`), raw `sqlite3.connect()` FD leaks, `?v=N` / `ASSET_VERSION` / `CACHE_NAME` drift, and `window.open(..., "noopener")` `blob:` traps.
- **`core/panels.md`**: Added the **Fresh-Context Adversarial Review Rule** (delegate panels/audits to fresh read-only contexts when supported to eliminate self-confirmation bias) and the **Anti-Sycophancy Panel Output Contract**.
- **`core/collaboration.md`**: Added the **Co-Architect Output Contract** and **Long-Session & Context-Compaction Hygiene**.

### Refined
- **Single Source of Truth Deduplication**: Converted [`core/blind-spots.md`](core/blind-spots.md) into crisp trigger checklists linking to canonical specs in `core/*.md` and `playbooks/*.md`; tightened [`core/architecture.md`](core/architecture.md) and [`PRINTER.md`](PRINTER.md) into `IF / THEN` and `Avoid → Prefer` patterns.
- **Templates & Governance**: Synced [`templates/CONTRACTS_TEMPLATE.md`](templates/CONTRACTS_TEMPLATE.md) (`TRUST_PROXY`, `Origin: null`, `fetch(..., { cache: "no-store" })`), [`templates/PROJECT_AGENTS.md`](templates/PROJECT_AGENTS.md), [`evolution/UPDATING.md`](evolution/UPDATING.md) (`core/` vs. `playbooks/` placement rule), and [`README.md`](README.md).

---

## [1.0.3] — 2026-11-30

### Refined
- **`core/design-philosophy.md` & `core/blind-spots.md`**: Clarified nested touchscreen scroll containment (`overscroll-behavior-y: contain` + `touch-action: pan-x pan-y`) to avoid single-axis `pan-y` blocking horizontal tablet swiping.
- **`core/architecture.md` & `core/blind-spots.md`**: Added client-side `fetch(..., { cache: "no-store" })`, polling guards for active inputs/unsaved drafts, and PWA wake re-sync (`visibilitychange` / `pageshow` / `online`), plus URL/token scrubbing in error logs and client error messages.

---

## [1.0.2] — 2026-11-30

### Added & Refined
- **`core/architecture.md`**: Added plain-HTTP LAN `window.crypto.subtle` secure-context guidance, CSP-safe `blob:` `window.open` (`noopener` returns `null`) & external helper-script pattern, `TRUST_PROXY` gating + `Origin: null` rejection + disabled directory listings, 3-way conflict merging on HTTP `409`, and Android PWA raster PNG icon requirement.
- **`core/blind-spots.md`**: Added unreachable-server vs. first-run setup distinction (never fall back to "Create Admin" on 5xx/network errors), mobile input ergonomics (`inputmode`, one-tap progression, quick timestamp editing), 3-way conflict merging, and `TRUST_PROXY` / `crypto.subtle` LAN HTTP checks.

---

## [1.0.1] — 2026-11-30

### Refined
- **`core/architecture.md`**: Clarified Docker non-root `appuser` volume guidance to default to named Docker volumes (avoiding Linux/NAS/Raspberry Pi `chown` permission errors) while documenting host bind mounts as an opt-in.

---

## [1.0.0] — Initial Synthesis

Synthesized the complete personal software factory operating system from real-world iterations across prior self-hosted projects (household coordination wall hub and self-hosted life-skills mastery platform), unified under Steve Krug's *Don't Make Me Think* philosophy and lightweight Compound Engineering.

### Added
- **`PRINTER.md`**: Canonical, token-efficient LLM entry point with fast boot sequence, task-triggered routing, seven non-negotiable defaults, Compound Engineering loop, verification gate, and conflict precedence.
- **`core/collaboration.md`**: Division of strengths (what the Builder brings vs. what the Agent owns), Co-Architect First workflow, Compound Engineering loop, code-review triage pattern (safe auto-fixes vs. behavioral/UX set-asides), concise communication, and strict Git discipline.
- **`core/blind-spots.md`**: Proactive checklists for all 4 core blind spots — State-Transition & Edge-Case Matrices, First-Time User Discoverability, Hardware Data-Entry Ergonomics, and Data Lifecycle / Concurrency / Security / Caching.
- **`core/design-philosophy.md`**: Complete UI/UX system rooted in Steve Krug (*Don't Make Me Think*): Content Not Chrome, Subtle Visual Encoding, Direct Manipulation Pre-Code Mechanical Test (*One Surface, Not Two*, *Selection IS Preview*, *Data Shape Over Modes*), Spatial Stability & Zero Double-Gate Tax, Progressive Disclosure, context-dependent Visual System strategy, Physical Form Factor craft, and respectful plain-language copy.
- **`core/architecture.md`**: Modular-by-default architecture, Uniform Abstractions (*No Special Cases*), Zero-Ceremony Drop-In Modularity, Event/Intent decoupling, Zero-Dependency Resilience (Python 3 stdlib + SQLite WAL + Vanilla ES/CSS), Single Source of Truth (`docs/CONTRACTS.md`), Non-Destructive/Reversible Persistence, LAN/Self-Hosted Security Baseline, Caching parity, Testing gates, and 3-Tier Deployment standard.
- **`core/panels.md`**: Named Advisory Review Panels (**Design Review Panel**, **Architecture Panel**, **Content & Curriculum Review Panel**), Research & Zero-Hallucination Evidence-Vetting standards, Fresh-Eyes Holistic Review protocol, and Multi-Lens Scorecard template.
- **`evolution/UPDATING.md`** & **`evolution/DESIGN_EVOLUTION.md`**: Self-improvement governance protocol and concrete before/after design lineage.
- **`templates/`**: Ready-to-use starters (`PROJECT_AGENTS.md`, `CONTRACTS_TEMPLATE.md`, `SOLUTION_NOTE.md`).
