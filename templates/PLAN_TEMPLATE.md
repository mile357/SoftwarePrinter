# Active Plan — <Slice / Phase Name>

> **Ephemeral Working File (`docs/ACTIVE_PLAN.md`)**: Use **only** for multi-session slices, multi-day phases, or high-risk migrations — **never** for trivial single-session fixes.
>
> **Closeout Rule (Distill & Delete)**: When this phase ships, promote lasting invariants & architectural "why" decisions into `docs/CONTRACTS.md`, save recurring gotchas to `docs/solutions/` via `compound-save`, and **delete this file** (Git history is the immutable archive). Never leave completed plans sitting in the active tree to mislead future sessions.
>
> **Data-Classification Rule**: Keep credentials, API tokens, private LAN IPs/hostnames, personal names, and machine-specific paths out of this file.

---

## 1. Goal & Scope
- **Outcome**: <1–2 sentences describing what "done" looks like.>
- **Out of Scope**: <What this slice explicitly will NOT touch.>

---

## 2. Key Decisions (Mini-ADRs)
Record consequential choices and *why* so resumed sessions never re-litigate settled trade-offs:

- **YYYY-MM-DD — <Decision>**: <Chosen option> *(Why: <1-line rationale>; Rejected: <alternative>).*

---

## 3. Execution Checklist (Dependency Order)
- [ ] <Step 1 — concrete deliverable & verification>
- [ ] <Step 2 — concrete deliverable & verification>
- [ ] <Step 3 — automated tests + `scripts/audit_baseline.py`>

---

## 4. Open Questions / Blockers
- <None — or list specific missing inputs blocking downstream steps.>

---

## 5. Execution Log (Append-Only)
After each session or major batch, append a crisp dated entry so the next session resumes cleanly after compaction or a break:

### YYYY-MM-DD — <Short Milestone Label>
- **Completed**: <Verified files/behavior implemented and tests run.>
- **Next Action**: <Exact first step for the next session.>
- **Blockers / Notes**: <Any edge case, open question, or condition.>

---

## 6. Closeout Distillation Checklist *(Run Before Deleting)*
- [ ] Lasting schemas, APIs, and key "why" decisions promoted to `docs/CONTRACTS.md`.
- [ ] Non-obvious gotchas saved to `docs/solutions/` and `docs/solutions/INDEX.md` rebuilt.
- [ ] All automated tests and mechanical audits passing.
- [ ] Delete `docs/ACTIVE_PLAN.md` once the slice is verified and accepted.
