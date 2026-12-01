---
name: architecture
description: "Apply SoftwarePrinter system architecture, modular contracts, readiness gate, and stack playbooks when designing or modifying schemas, APIs, backend/frontend modules, persistence, concurrency, security, or deployments."
---

# Architecture Skill

> **Mandatory Load Gate**: Do **not** design or edit architecture from this shim alone. Read the canonical spec(s) below before acting.

## 1. Load Canonical Specs
- **Project truth first**: Active project's `docs/CONTRACTS.md`, `docs/solutions/INDEX.md`, and `docs/ACTIVE_PLAN.md` (if present).
- **Always read**: [`../../core/architecture.md`](../../core/architecture.md)
- **Load matching stack playbooks only**:
  - Python stdlib / SQLite / Docker → [`../../playbooks/python-sqlite-docker.md`](../../playbooks/python-sqlite-docker.md)
  - Self-hosted web / REST / PWA / LAN HTTP / proxy → [`../../playbooks/self-hosted-web-pwa.md`](../../playbooks/self-hosted-web-pwa.md)

## 2. Execution & Verification Gates
1. Open-ended architectural question → make **zero edits** and follow Co-Architect output ([`../../core/collaboration.md`](../../core/collaboration.md)).
2. Large slice or schema migration → emit a brief Readiness Gate first; for multi-session work, use `docs/ACTIVE_PLAN.md`.
3. Update `docs/CONTRACTS.md` in the same change and run automated tests + `python3 scripts/audit_baseline.py .` (if present).
