---
name: architecture
description: "Apply SoftwarePrinter system architecture, modular contracts, readiness gate, and stack playbooks when designing or modifying schemas, APIs, backend/frontend modules, persistence, concurrency, security, or deployments."
---

# Architecture Skill

Use this workflow when designing or modifying backend/frontend modules, schemas, REST/CLI contracts, persistence, caching, security, or deployment setup.

## Procedure

1. **Check Project Contracts & Memory First**: Read the active project's `docs/CONTRACTS.md` and `docs/solutions/INDEX.md` (or `docs/solutions/README.md`) before proposing or writing code.
2. **Load Canonical References**:
   - Always read [`../../core/architecture.md`](../../core/architecture.md).
   - Load only matching stack runbooks:
     - Python stdlib / SQLite / Docker / home-server → [`../../playbooks/python-sqlite-docker.md`](../../playbooks/python-sqlite-docker.md)
     - Self-hosted web / REST API / PWA / Service Worker / LAN HTTP / proxy → [`../../playbooks/self-hosted-web-pwa.md`](../../playbooks/self-hosted-web-pwa.md)
3. **Co-Architect & Readiness Gate**:
   - If the request is an architectural question (*"Should we do A or B?"*), make **zero edits** and output Options & Trade-Offs, Blind-Spot Risks, one Concrete Recommendation, and a Go-Ahead Prompt ([`../../core/collaboration.md`](../../core/collaboration.md)).
   - Before executing a large vertical slice or schema migration, emit a 2–3 line Readiness Gate (`Proceed` / `Proceed with condition` / `Pause for [specific missing input]`), separating verified facts from assumptions.
4. **Design Invariants**:
   - Modular by default (small cohesive files), uniform abstractions (*"No Special Cases"*), event/intent decoupling with error boundaries, reversible/append-only persistence, and zero-dependency resilience.
   - Update `docs/CONTRACTS.md` in the same change whenever schemas, endpoints, or module exports change.
5. **Verify**: Run automated tests and `python3 scripts/audit_baseline.py .` (if present) before reporting done.
