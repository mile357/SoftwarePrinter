# Software Architecture & Engineering Standards

> **Purpose**: Defines how systems are structured, decoupled, persisted, secured, cached, tested, and deployed so they remain small enough to understand in an afternoon yet resilient enough to run unattended for years.

---

## 1. Core Architectural Pillars

### 1.1 Default to Modular Architecture (Never Monolithic)
- Structure both backend and frontend code into **focused, cohesive modules with single responsibilities and clean public boundaries** (e.g., domain-specific backend modules under an engine package like `engine/` or `lc_engine/`, and native ES modules under `public/js/`).
- **Never accumulate unrelated views, modals, or workflows into a single monolithic host file.** When building or expanding features (such as an Admin/Guide Hub or multi-view workspace), split new views and subsystems into dedicated modules automatically from the start.

### 1.2 Uniform Abstractions ("No Special Cases")
- Never hard-code "special" widgets, entities, or features into the core host when the capability can be generalized.
- *Example*: Rather than hard-coding a pinned 2-column Calendar into the app shell, give the layout engine a standard `size: "double"` capability so Calendar is just another modular extension.
- *Example*: Support arbitrary N-ring or N-tier data structures in graph/layout engines rather than hard-coding "3 rings forever."

### 1.3 Zero-Ceremony Drop-In Modularity
- Features, extensions, content packs, and themes should be **self-contained, drop-in modules** (e.g., one file or folder in an auto-discovered directory scanned by the server) honoring the Open-Closed Principle.
- Adding a new module should **never** require editing core host files, registering routes manually, or running a build pipeline.
- Document every drop-in contract in a `README.md` right inside the drop-in directory.

### 1.4 Strict Decoupling via Events, Intents & Contracts
- Modules must **never** reach into another module's internal state or DOM/data structures.
- Cross-module communication goes strictly through a standardized **event/intent bus** (e.g., `ctx.canHandle(eventName)` and `ctx.emit(eventName, payload)`) or documented public contracts so any module can be disabled or removed without breaking others.
- Wrap third-party or drop-in module render calls in `try / catch` **error boundaries** with a non-crashing fallback card so one broken module never blanks the entire app.

### 1.5 Zero-Dependency Resilience (Longevity Over Churn)
- Favor standard, durable platform and browser primitives that run identically across macOS development and Linux/Raspberry Pi/NAS/Docker deployment **five years from now with zero rot**:
  - **Backend**: Python 3.9+ standard library (`http.server.ThreadingHTTPServer`, `sqlite3`, `hashlib`, `hmac`, `secrets`, `urllib.request`, `zipfile`, `zoneinfo`, `json`, `pathlib`, `threading`) — zero `pip` dependencies unless strictly justified by the problem domain.
  - **Frontend**: Native browser ES modules (`type="module"`), vanilla CSS custom properties, vanilla HTML/SVG — zero `node_modules`, zero bundler, zero transpiler.
  - **Database**: Embedded SQLite in `WAL` mode — zero external database daemons to administer.

### 1.6 Single Source of Truth (`docs/CONTRACTS.md`)
- Maintain a project-level `docs/CONTRACTS.md` defining tech stack invariants, SQLite schema, REST API endpoints, file/pack schemas, and frontend module exports.
- Every module and test communicates strictly across these contracts. Do not invent ad-hoc field names or drift from the contract without updating it in the same change.

---

## 2. Persistence, Concurrency & Data Safety

### 2.1 SQLite Hygiene (Non-Negotiable)
- **WAL Mode + Normal Durability**: Enable `PRAGMA journal_mode=WAL` and `PRAGMA synchronous=NORMAL` (avoids unnecessary `FULL` fsync wear on home-server SSDs/SD cards).
- **Deterministic FD Closing**: Always open connections through a `@contextlib.contextmanager` helper (`with _connect_db() as conn:`) with `try: yield conn finally: conn.close()`. Never rely on raw `with sqlite3.connect(...) as conn:`, which commits/rolls back transactions but leaks file descriptors!
- **Explicit Locking**: Guard SQLite writes and shared in-process caches with a module-level `threading.RLock()` (`DB_LOCK` / `STATE_LOCK`).
- **Keep Crypto Outside Locks**: Never run CPU-intensive hashing (e.g., `120,000`-iteration PBKDF2) while holding `DB_LOCK` — hash/verify outside the lock so concurrent reads/writes don't stall.
- **Atomic Upserts & Parameterized SQL**: 100% parameterized queries (`?`) or static DDL. Use `INSERT ... ON CONFLICT DO UPDATE` rather than assuming a singleton row already exists.
- **Self-Healing Startup**: Guard `json.loads` on stored blobs so corrupted JSON recovers cleanly rather than crash-looping the server.
- **Integer Scaling for Fractional Scores**: Store fractional scales (like `0.0–4.0` half-steps) as integers (`level_x2` in `0..8`) in SQLite to prevent floating-point drift.

### 2.2 Multi-Device Concurrency
- For shared-state apps, use lightweight polling paired with **optimistic concurrency** (`_updatedAt` checks returning HTTP `409` with the latest server state on mismatch) and **dirty-key / dirty-slot merging** (checking both top-level keys and per-instance `slotData` keys) or **3-way merging against last-synced state** (or a user-visible conflict choice) — never blindly retry a `409` with stale local state. Pause background polls while the user has active input focus or unsaved drafts, and trigger immediate re-sync on `visibilitychange`, `pageshow`, and `online` so waking PWAs never display stale state.
- For offline-capable mobile companions, reconcile collections by **item `id`** with local tombstones rather than blind full-array overwrites.
- Reject empty `{}` state-save payloads with HTTP `400` so a glitchy client can never wipe the database.

### 2.3 Non-Destructive, Reversible Persistence
- Prefer **append-only ledgers** + derived live computation (never mutable counters that can drift or double-count on rollback/re-earn).
- Prefer **soft-archiving** (`archived_at`), **conditional suspension** (preserving earned history when an upstream prerequisite is rolled back), **reversible rollback batches (`undo`)**, and **trash cans** (e.g., 20-item restore) over hard deletes.
- Provide **backups out of the box**:
  - Automatic daily rolling backups (e.g., 3:00 AM snapshots with retention pruning) AND/OR
  - One-click live consistent backup download via `sqlite3.Connection.backup()` under `DB_LOCK`.
- When syncing upstream community/GitHub content with local edits, use a **3-way hash diff** (base hash vs. local override vs. upstream) so upstream updates never silently overwrite local customizations.

---

## 3. Security Baseline (Self-Hosted & LAN-First)

- **Strict Content Security Policy (CSP)**:
  - `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'self'`
  - **Zero inline `<script>` tags and zero `onclick=` / `on*=` attributes anywhere.** Attach all handlers via `addEventListener` in ES modules. Printable `blob:` views inherit the opener's CSP and must be either script-free or load a versioned same-origin helper script. When opening a `blob:` tab, avoid `window.open(url, "_blank", "noopener,noreferrer")` (which always returns `null` by spec and triggers popup-blocked fallbacks); instead call `window.open(url, "_blank")`, check truthiness, set `win.opener = null`, and schedule `URL.revokeObjectURL(url)`.
- **Standard Security Headers**: Always emit `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, and `Referrer-Policy: strict-origin-when-cross-origin`. Disable directory listings on static file servers.
- **CSRF & Reverse Proxy Support**:
  - Mutating requests (`POST`, `PUT`, `DELETE`) enforce same-origin `Origin` checks (when present, explicitly rejecting `Origin: null`) and `Content-Type: application/json` (`415` otherwise).
  - Support `X-Forwarded-Host`, `X-Forwarded-Proto`, configured public origin env vars, and default port stripping (`:80`/`:443`) so deployments behind Traefik/Caddy/Coolify/Nginx work seamlessly — but only trust forwarded headers when explicitly behind a trusted reverse proxy (e.g., `TRUST_PROXY=1` or loopback peer).
- **Client-Side Web Crypto on Plain LAN HTTP**:
  - Browsers disable `window.crypto.subtle` outside secure contexts (`https://`, `localhost`), while `crypto.getRandomValues` remains available. Apps using client-side cryptography on plain-HTTP LAN deployments must either require HTTPS or ship a NIST-verified pure-JS fallback sharing the exact same wire format and AAD.
- **Auth & Rate Limiting**:
  - Hash PINs/passwords with PBKDF2-HMAC-SHA256 (`>= 120,000` iterations) + per-user random salt, using `hmac.compare_digest`.
  - Session cookies: `HttpOnly; SameSite=Lax; Path=/` (and `Secure` automatically when HTTPS/`X-Forwarded-Proto: https` or explicitly configured).
  - Persist auth/PIN failure rate limits in SQLite (escalating cooldown + `429 Retry-After`) so restarts don't reset brute-force protection.
  - Prevent archiving or demoting the last active Admin; invalidate sessions on credential change or demotion; provide an emergency CLI recovery script.
- **Input, Path & Network Hardening**:
  - Escape all user-rendered HTML (`escapeHtml()`) and validate/sanitize hex colors, URLs (`https://` only where external links are stored — never `javascript:`), and SVG uploads.
  - Enforce `os.path.realpath` containment against path traversal and Zip-Slip on archive extraction.
  - Enforce anti-SSRF + DNS-rebinding protection (validate resolved IPs and connected socket peer IPs against private/loopback/link-local/CGNAT ranges, with explicit opt-in env flag like `ALLOW_LAN_ICS=1` for self-hosted LAN feeds).
  - **Secret Redaction**: Mask private tokens/URLs before sending state to clients, restore the stored secret if a client posts back the masked placeholder, and scrub URLs/tokens from server error logs and client error messages.
- **Honest Security Posture Documentation**:
  - Clearly document when an app is designed for a trusted LAN (e.g., Name + 4-digit PIN) vs. public internet, and recommend Tailscale/WireGuard or an auth proxy (Cloudflare Access, Authelia, Caddy) for remote access.

---

## 4. Caching, Routing & Runtime Hygiene

- **API Responses**: Every `/api/*` response MUST include `Cache-Control: no-store`, and client live-state polls should pass `fetch(..., { cache: "no-store" })`. Normalize trailing slashes on `/api/*` routes.
- **Static Asset Cache-Busting Parity**:
  - When using manual integer asset versions (`?v=N` / `ASSET_VERSION` / `CACHE_NAME`), increment them consistently across **every** entry point (`index.html`, companion HTML pages, `sw.js`, theme boot/engine loaders, and relative ES imports).
  - Explicitly exclude `/api/` from Service Worker `CacheStorage`.
- **PWA Installability**: Include raster PNG icons (e.g., `192×192` and `512×512`) in `manifest.json` — Android Chrome will not treat SVG-only manifests as installable.
- **Cross-Platform & Container Hygiene**:
  - Avoid POSIX-only format flags (e.g., use `strftime("%I:%M %p").lstrip("0")` instead of `%-I`).
  - Register a graceful `SIGTERM` handler in Python servers so Docker PID 1 stops cleanly without waiting 10 seconds for `SIGKILL`.
  - Provide a lightweight `GET /api/health` endpoint (no heavy scans) for container healthchecks.
  - Run Docker containers as a non-root user (`appuser`) and default to named Docker volumes so write permissions work out of the box on Linux, Raspberry Pi, and NAS hosts without host `chown` friction (document bind mounts as an opt-in for direct host file editing).

---

## 5. Testing & Verification Gates

- Maintain a **zero-dependency automated test suite** (`python3 -m unittest discover -s tests -v`, plus Node VM frontend tests if applicable) covering:
  - API contracts, auth/rate-limiting, concurrency (`409`), and rollback/ledger invariants.
  - Schema/content validators (e.g., DAG acyclicity, strict schema compliance, asset-version parity).
  - Link/resource health checks whenever external URLs are authored or changed.
- Run the full relevant test gate before declaring any change complete.

---

## 6. Three-Tier Self-Hosted Deployment Standard

Document and support three frictionless deployment paths in every self-hosted project's `README.md`:

1. **Tier 1 — Direct Run (`python3 server.py`)**: Zero config on any Mac, Linux machine, or Raspberry Pi.
2. **Tier 2 — Docker Compose (`docker compose up -d`)**: One-command deployment for home servers, Synology NAS, or Portainer with persistent volumes and `TZ` support.
3. **Tier 3 — Reverse Proxy / PaaS / Remote Access**: Clear guidance for Coolify, Tailscale Serve/HTTPS, Caddy/Traefik, or iPad/Android wall-display PWA setup.
