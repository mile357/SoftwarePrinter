# <Project Name> — Architecture & Schema Contracts

> **Single Source of Truth** for all backend modules, frontend modules, drop-in extensions, and tests.
> Every module communicates strictly across these contracts. Do not invent ad-hoc field names or reach across module internals.

---

## 1. Tech Stack & Runtime Invariants

- **Backend**: Python 3.9+ standard library only (zero third-party pip packages unless explicitly justified below).
- **Database**: SQLite in WAL mode (`PRAGMA synchronous=NORMAL`), path configurable via `<PROJECT>_DB_PATH`. Guard writes with `DB_LOCK = threading.RLock()`. Close connections deterministically via `@contextlib.contextmanager`. Keep crypto hashing outside locks.
- **Frontend**: Native ES modules (`type="module"`), vanilla CSS & SVG, zero bundler.
- **Security & Caching**:
  - Strict CSP (`default-src 'self'; script-src 'self'; ...`) — zero inline `<script>` or `on*=` attributes; disable static directory listings.
  - Same-origin `Origin` checks on mutations (explicitly rejecting `Origin: null`, trusting `X-Forwarded-Host` / `X-Forwarded-Proto` only when `TRUST_PROXY=1` or loopback peer) and `Content-Type: application/json` (`415` otherwise).
  - `Cache-Control: no-store` on all `/api/*` responses paired with client `fetch(..., { cache: "no-store" })` on live-state polls.
  - Static asset version parity: `?v=1` matching `ASSET_VERSION = "1"`.
- **Target Form Factors**: <Desktop / Tablet / Wall Touchscreen (`>= 44px` touch targets) / Mobile Companion / Printable Offline Views>.

---

## 2. Data Model & SQLite Schema

```sql
-- Define canonical tables, constraints, and indexes here.
```

---

## 3. REST API Contract

All endpoints return JSON with `Cache-Control: no-store`. Errors return `{"error": "<message>"}` with appropriate HTTP status (`400`, `401`, `403`, `404`, `409`, `415`, `429`).

- `GET /api/health` → `{"ok": true}`
- `<Add endpoints grouped by domain>`

---

## 4. Drop-In Module / Extension / Content Contracts

<Document auto-discovered folder structure, manifest JSON schema, and event bus contracts (`ctx.emit` / `ctx.canHandle`), if applicable.>

---

## 5. Frontend Module Boundaries

<Document exported APIs for major frontend modules so no module reaches into another's internals.>

---

## 6. Key Architectural Decisions

<Concise record of lasting "why" decisions distilled from completed phases (date, decision, rationale, rejected alternative) so future sessions don't re-litigate settled architecture.>
