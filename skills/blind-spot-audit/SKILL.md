---
name: blind-spot-audit
description: "Run a proactive pre-code edge-case check or comprehensive post-code audit across SoftwarePrinter's 4 Blind Spots (state matrices, discoverability, hardware ergonomics, lifecycle/concurrency/caching/security) with safe-fix vs. UX-discussion triage."
---

# Blind-Spot Audit Skill

> **Mandatory Load Gate**: Do **not** audit from this shim alone. Read the canonical checklist(s) below before acting.

## 1. Load Canonical Specs
- **Always read**: [`../../core/blind-spots.md`](../../core/blind-spots.md)
- **For existing-codebase audits**: Also read Section 5 (*Code Review & Audit Triage Pattern*) of [`../../core/collaboration.md`](../../core/collaboration.md).
- **Load matching playbooks** linked from `core/blind-spots.md` for touch/kiosk, SQLite/Docker, or web/PWA specifics.

## 2. Execution & Verification Gates
1. Systematically inspect all 4 Blind Spots from [`../../core/blind-spots.md`](../../core/blind-spots.md).
2. Split existing-code findings into **Safe Non-Behavioral Hardening** (fix + test) vs. **Behavioral / UX Changes** (present for Builder decision — never alter UX silently).
3. Run automated tests and `python3 scripts/audit_baseline.py .` (if present).
