# Playbook: Self-Hosted Web Apps, PWAs & LAN HTTP

> **Load when**: Building or auditing browser frontends, REST APIs, PWAs/Service Workers, reverse-proxy deployments, or LAN-hosted web apps.
> Complements universal principles in [`../core/architecture.md`](../core/architecture.md).

---

## 1. Strict CSP, Security Headers & `blob:` Tabs

- **Default Strict CSP**:
  - `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'self'`
- **Zero Inline Scripts or Event Attributes**:
  - *Avoid* inline `<script>` blocks or `onclick=` / `on*=` attributes anywhere.
  - *Prefer* `addEventListener` inside native ES modules (`type="module"`).
- **CSP-Safe `blob:` Views (e.g., Printable Worksheets)**:
  - `blob:` tabs inherit the opener's CSP — keep them script-free or load a versioned same-origin helper script.
  - *Avoid* `window.open(url, "_blank", "noopener,noreferrer")` (returns `null` by spec and triggers popup-blocked fallbacks).
  - *Prefer* `const win = window.open(url, "_blank");` → check truthiness → set `win.opener = null` → schedule `URL.revokeObjectURL(url)`.
- **Standard Headers**: Always emit `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, and `Referrer-Policy: strict-origin-when-cross-origin`.

---

## 2. CSRF, Reverse Proxies & Plain-HTTP LAN Crypto

- **CSRF & Content-Type Enforcement**:
  - On mutating requests (`POST`, `PUT`, `DELETE`), enforce same-origin `Origin` checks when present (**explicitly rejecting `Origin: null`**) and require `Content-Type: application/json` for non-empty bodies (`415` otherwise).
- **Gated Proxy Trust**:
  - Support `X-Forwarded-Host`, `X-Forwarded-Proto`, configured public origin env vars, and default port stripping (`:80`/`:443`) for Traefik/Caddy/Coolify/Nginx.
  - **Only trust forwarded headers** when behind a trusted reverse proxy (`TRUST_PROXY=1` or loopback peer).
- **Client-Side Web Crypto on Plain-HTTP LAN Origins**:
  - Browsers disable `window.crypto.subtle` outside secure contexts (`https://`, `localhost`), while `crypto.getRandomValues` stays available.
  - On plain-HTTP LAN deployments (`http://*.sslip.io`, LAN IPs), either require HTTPS or ship a NIST-verified pure-JS fallback sharing the exact same wire format and AAD.

---

## 3. Auth, Secrets & Network Hardening

- **Auth & Persistent Rate Limiting**:
  - Hash PINs/passwords with PBKDF2-HMAC-SHA256 (`>= 120,000` iterations) + per-user random salt using `hmac.compare_digest`.
  - Session cookies: `HttpOnly; SameSite=Lax; Path=/` (auto-enable `Secure` on HTTPS / trusted `X-Forwarded-Proto: https` or explicit env flag).
  - Persist auth failure rate limits in SQLite (escalating cooldown + `429 Retry-After`) so restarts don't clear lockouts.
  - Prevent demoting/archiving the last active Admin; invalidate sessions on credential change or demotion; ship an emergency CLI recovery script.
- **Input, Path, SSRF & Secret Redaction**:
  - Escape user HTML (`escapeHtml()`) and validate/sanitize hex colors, external `https://` URLs (never `javascript:`), and SVG uploads.
  - Verify `os.path.realpath` containment against path traversal and Zip-Slip.
  - Enforce anti-SSRF + DNS-rebinding checks on outbound fetches (validate resolved IPs and connected socket peer IPs against private/loopback/link-local/CGNAT ranges, with an explicit opt-in flag like `ALLOW_LAN_ICS=1` for self-hosted LAN feeds).
  - **Secret Redaction**: Mask private tokens/URLs before sending state to clients, restore stored secrets if a client posts back the redacted placeholder, and **scrub URLs/tokens from server error logs and client error messages**.

---

## 4. Multi-Device Concurrency & Polling Discipline

- **Never Blindly Overwrite on Conflict**:
  - Use optimistic concurrency (`_updatedAt` returning HTTP `409` with latest server state) paired with dirty-key/dirty-slot merging (including nested `slotData` keys) or **3-way merging against last-synced state** (or a user-visible conflict choice). Never blindly retry a `409` with stale local state.
- **Polling & Waking PWA Guards**:
  - Pause background polls while the user has active input focus or unsaved drafts.
  - Trigger immediate re-sync on `visibilitychange`, `pageshow`, and `online` so waking PWAs never show stale state.
- **Offline Companion Sync & Empty-Body Protection**:
  - Reconcile offline-edited collections by item `id` with local tombstones rather than blind full-array overwrites.
  - Reject empty `{}` state-save payloads with HTTP `400` so a glitchy client can never wipe stored state.
- **Unreachable Server vs. First-Run Setup**:
  - If `/api/auth/bootstrap-status` or initial status fails due to a network error or 5xx proxy error, show a clear *"Server unreachable / Retry"* state — never fall back to a *"Create Admin / First-Run Setup"* screen.

---

## 5. Caching, Asset Parity & PWA Installability

- **No-Store APIs (Server + Client)**:
  - Send `Cache-Control: no-store` on every `/api/*` response.
  - Pass `fetch(..., { cache: "no-store" })` on client live-state polls.
  - Explicitly exclude `/api/` from Service Worker `CacheStorage`.
- **Manual Asset-Version Parity**:
  - Increment `?v=N`, `ASSET_VERSION`, and `CACHE_NAME` consistently across **every** entry point (`index.html`, companion pages, `sw.js`, theme boot/engine loaders, and relative ES imports). Verify with grep or [`../templates/audit_baseline.py`](../templates/audit_baseline.py).
- **Android PWA Icons**:
  - Include raster PNG icons (`192×192` and `512×512`) in `manifest.json` — Android Chrome will not treat SVG-only manifests as installable.
