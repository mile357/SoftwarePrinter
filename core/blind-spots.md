# Blind Spots to Proactively Catch

> **Purpose**: Because the Builder focuses heavily on visual minimalism, iterative feel, and clean modular boundaries, the Agent must **proactively watch for and catch these four areas before, during, and after implementation** — without waiting to be asked.

---

## Blind Spot 1: State-Transition & Edge-Case Matrices

**Why it happens**: It is easy to design for the clean, populated happy path and overlook boundary transitions, empty states, collisions, or partial failures.

**What the Agent must do BEFORE writing code**:
Explicitly map out the state-transition and boundary matrix for any spatial layout, proportional visual scale, state machine, graph/unlock logic, or bulk edit:

- **Min / Max Bounds**:
  - *What happens when `current <= min` or `current >= max`?* (e.g., current temperature colder than the forecast low or hotter than the forecast high on a proportional weather bar; 0 items vs. 100+ items; single-tier vs. N-ring layouts.)
- **Spatial & Slot Collisions**:
  - *What happens when moving, expanding, or splitting an item into an already-occupied slot, a half-occupied slot, or at the edge of the viewport?*
  - Handle **non-destructive displacement** on the first pass — never silently overwrite or drop sibling items.
- **Empty, Partial & Suspended States**:
  - *What does a brand-new install, an empty widget/list, a 1-of-2 pending endorsement, or a rolled-back prerequisite (`locked_suspended`) look like?*
  - Start new user-created containers cleanly (no confusing fake data once real use begins) while still making the first step obvious.
- **Clear vs. Omit Semantics in Partial Updates**:
  - Distinguish between an **omitted** key (preserve existing value) and an **explicit `null` / `{}`** value (reset/clear to default) in update APIs.
- **Failure & Malformed Input Paths**:
  - What happens on empty `{}` request bodies (must never wipe stored state), malformed external dates/feeds (skip the bad item, don't abort the entire feed), transient DNS/upstream glitches (serve last-known cached data), corrupted JSON on disk (self-heal instead of crash-looping), or a broken drop-in module (isolate via error boundary)?
  - **Distinguish unreachable servers from first-run/empty setup**: If a bootstrap or `/api/auth/status` call fails due to a network error or 5xx proxy error, show a clear *"Server unreachable / Retry"* state — never fall back to a *"Create Admin / First-Run Setup"* screen.

---

## Blind Spot 2: Discoverability for First-Time Users

**Why it happens**: Ruthlessly stripping chrome, borders, permanent buttons, and verbose text labels makes everyday use calm for the Builder — but can make interactions or visual encodings completely invisible to a spouse, child, teammate, guest, or first-time self-hoster.

**What the Agent must do**:
Whenever chrome or text is removed, run the **Fresh-Eyes Discoverability Check**:

- **Flag Invisible Triggers**:
  - If adding an item, editing a row, or opening settings is hidden behind a quiet header tap or `•••` drawer, flag whether a first-time user looking at a *populated* list will know how to act.
  - Propose subtle, zero-clutter cues (e.g., empty-state guidance, a gentle optional first-run tour, a quiet contextual trigger, accessible tooltips, or a clear `unmet_requirements` teaser explaining *why* something is locked and *how* to unlock it).
- **Verify Visual Encodings Are Decodable**:
  - Thresholded or symbolic displays (e.g., proportional temperature bars, icon-only action rows, badge pips, dotted pending arcs) must remain readable without a manual. Add accessible `title`/`aria-label` tooltips on iconic buttons and plain-language micro-explanations where ambiguity exists.
- **Check Onboarding & Setup Flows**:
  - Ensure first-run bootstrap (creating the first user/admin, initial empty view, self-hosting setup) guides a non-technical user cleanly without needing to read source code.

---

## Blind Spot 3: Ergonomics of Data Entry on Target Hardware

**Why it happens**: Features are often developed on a laptop with a physical keyboard and mouse, then used daily on a wall-mounted touchscreen, tablet, or phone.

**What the Agent must do**:
Always evaluate every input flow against the **actual target hardware**:

- **Flag Typing-Heavy Flows on Touchscreens / Kiosks**:
  - Call out syntax strings (e.g., `"Name: Task"`), comma-separated lists (awkward punctuation shifting on tablet keyboards), or pasting 120-character URLs (`.ics` feeds, repo URLs) on a wall screen.
- **Propose Tap-First & Companion Alternatives**:
  - Replace free-text syntax with tap-first chips, toggles, multi-selects, or quick-pick lists.
  - Leverage the LAN/companion pattern: let users scan a QR code or open the app URL on their phone/laptop on the same Wi-Fi to paste long URLs, manage recipes/packs, or carry a mobile companion view (e.g., `/go.html` pocket grocery list) that syncs automatically.
  - For shared-screen auth/approvals, use inline PIN/approver modals so a reviewer can endorse right on the active screen without logging the current user out.
- **Enforce Physical Touch Ergonomics**:
  - Minimum **`44px`** touch targets for primary buttons, PIN keys, nav controls, and action icons (never tiny `24px` delete targets next to check-off rows).
  - On mobile/tablet data-entry flows, use smart virtual-keyboard hints (`inputmode="decimal"` / `"numeric"`), one-tap progression for multi-step questions, and quick timestamp/date editing instead of wrestling awkward native pickers.
  - Prevent accidental browser pull-to-refresh without breaking horizontal tablet swiping: use `overscroll-behavior-y: contain` and `touch-action: pan-x pan-y` on nested scroll containers (avoid single-axis `touch-action: pan-y` inside horizontal viewports).
  - Protect destructive actions from accidental taps during casual scrolling or check-offs (keep delete inside edit mode, contextual drawer, or undoable trash).
  - Support clean keyboard navigation and Screen Wake Lock / offline printable worksheets where hardware calls for it.

---

## Blind Spot 4: Data Lifecycle, Concurrency, Security & Caching

**Why it happens**: Local single-browser testing hides what happens over weeks and months across multiple devices, background refreshes, container restarts, and browser caches.

**What the Agent must proactively account for**:

1. **Multi-Device Concurrency**:
   - Whole-blob state saves (`POST /api/state`) will clobber concurrent edits across LAN devices (e.g., phone at the store vs. kitchen tablet).
   - Use optimistic concurrency (`_updatedAt` / HTTP `409` conflict handling), dirty-key / dirty-slot merging (including nested `slotData` keys!), 3-way merging against last-synced state (or user-visible conflict choice), or item-level ID reconciliation with tombstones. Pause background polls while the user has active input focus or unsaved drafts, and re-sync on `visibilitychange`, `pageshow`, and `online` (especially for waking PWAs).
   - Guard SQLite writes with an explicit lock (`DB_LOCK` / `STATE_LOCK`), keep CPU-intensive hashing (e.g., PBKDF2) **outside** the lock, and close connections deterministically (`try / finally: conn.close()` — never assume Python's `with sqlite3.connect(...)` closes the file descriptor).
2. **Time-Based Resets, Archiving & Long-Term Growth**:
   - Ask early: *Should daily items (chores, checklists) auto-reset or archive at midnight? How is local timezone resolved? What happens to history/audit logs after a year?*
   - Prefer append-only ledgers, soft-archives (`archived_at`), bounded history windows, and automated rolling backups (e.g., 3:00 AM daily snapshots or one-click WAL-safe `.zip` backups via `sqlite3.Connection.backup()`).
3. **Browser, ES Module & Service Worker Caching**:
   - ES modules and PWAs cache aggressively. Never ship CSS/JS changes without consistent cache-busting:
     - Bump `?v=N` / `ASSET_VERSION` / `CACHE_NAME` across **every** entry point (`index.html`, companion pages, `sw.js`, dynamic loaders, and relative ES imports). Verify with grep or an automated test that no file drifted.
     - Always send `Cache-Control: no-store` on every `/api/*` response, pair live-state polls with client `fetch(..., { cache: "no-store" })`, and **explicitly exclude `/api/`** from Service Worker `CacheStorage`.
     - Account for graceful fallback if a background server process hasn't been restarted yet after an edit.
4. **Self-Hosted Security Baseline**:
   - Remember reverse proxies (Coolify/Traefik/Caddy/Nginx send `X-Forwarded-Host` and `X-Forwarded-Proto`) when checking CSRF `Origin` and `Secure` cookies — and gate forwarded-header trust behind `TRUST_PROXY` or a loopback peer while explicitly rejecting `Origin: null`.
   - Remember that browsers disable `window.crypto.subtle` on plain-HTTP LAN origins (`http://*.sslip.io`, LAN IPs) — client-side crypto must either require HTTPS or provide a verified pure-JS fallback.
   - Redact secret tokens (e.g., private `.ics` URLs) before sending state to clients, preserve them if a client posts the redacted placeholder back, and scrub URLs/tokens from server error logs and client error messages.
   - Enforce strict CSP, rate-limit PIN/auth attempts persistently in SQLite, protect against SSRF/path-traversal/Zip-Slip, and document the LAN vs. public-internet security boundary clearly.
