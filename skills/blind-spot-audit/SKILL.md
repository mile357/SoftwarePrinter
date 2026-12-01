---
name: blind-spot-audit
description: "Run a proactive pre-code edge-case check or comprehensive post-code audit across SoftwarePrinter's 4 Blind Spots (state matrices, discoverability, hardware ergonomics, lifecycle/concurrency/caching/security) with safe-fix vs. UX-discussion triage."
---

# Blind-Spot Audit Skill

Use this workflow to map edge cases before coding complex features, or to perform a thorough code/UX review of an existing codebase.

## Procedure

1. **Load Canonical References**:
   - Read [`../../core/blind-spots.md`](../../core/blind-spots.md) for the complete 4-area checklist.
   - For comprehensive audits of existing code, also read Section 5 (*Code Review & Audit Triage Pattern*) of [`../../core/collaboration.md`](../../core/collaboration.md).
2. **Audit All 4 Blind Spots Systematically**:
   - **1. State-Transition & Edge Matrices**: `0`, `min`, `max`, `100+`, spatial collisions, empty/partial/suspended states, omit vs. clear (`null`/`{}`), and network/5xx outage isolation (never fall back to First-Run Setup on a server error).
   - **2. First-Time Discoverability**: Invisible triggers on populated views, decodable visual encodings/tooltips, and zero-code onboarding.
   - **3. Hardware Ergonomics**: Typing-heavy flows on touchscreens, `>= 44px` hit targets, nested scroll containment, accidental-tap protection, `inputmode`.
   - **4. Lifecycle, Concurrency, Security & Caching**: `_updatedAt`/`409` optimistic concurrency, polling pause on active edits, wake re-sync, rollovers/backups, `no-store` + `?v=N` parity, SQLite FD hygiene, CSP/CSRF/`TRUST_PROXY`/`Origin: null`, secret redaction.
3. **Apply Audit Triage Pattern** *(when auditing an existing codebase)*:
   - **Bucket 1 — Safe, Non-Behavioral Hardening**: Fix security, stability, FD leak, caching, and clear touch-target bugs cleanly with tests and report in a crisp table.
   - **Bucket 2 — Behavioral / UX / Scope Changes**: Do **not** alter UX silently — present *What was found* + *Proposed direction* and wait for Builder approval.
4. **Verify**: Run automated tests and `python3 scripts/audit_baseline.py .` (if present).
