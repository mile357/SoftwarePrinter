# Blind Spots to Proactively Catch

> **Purpose**: Because the Builder focuses heavily on visual minimalism, iterative feel, and clean modular boundaries, the Agent must **proactively catch these four areas before, during, and after implementation** — without waiting to be asked.
>
> *Single Source of Truth*: This file is a crisp **trigger checklist**. For exact implementation patterns, follow the linked playbooks (`core/*.md` and `playbooks/*.md`).

---

## Blind Spot 1: State-Transition & Edge-Case Matrices

*Trigger: Before coding any spatial layout, proportional scale, state machine, unlock graph, or bulk/partial update.*

- **Min / Max Bounds**: Explicitly handle `current <= min`, `current >= max`, 0 items, 100+ items, and arbitrary N-tier/N-ring depth.
- **Spatial & Slot Collisions**: Handle moving, splitting, or expanding into occupied, half-occupied, or screen-edge slots with **non-destructive displacement** on the first pass.
- **Empty, Partial & Suspended States**: Design brand-new installs, empty widgets (start clean, no fake clutter), partial quorums (e.g., `1/2` pending), and suspended downstream items (`locked_suspended`) explicitly.
- **Omit vs. Clear Semantics**: Distinguish an **omitted** key (preserve existing value) from an **explicit `null` / `{}`** key (reset to default) in partial-update APIs.
- **Failure & Outage Isolation**:
  - *Avoid* crashing on malformed external dates/feeds, empty `{}` save bodies, corrupted JSON on disk, or broken drop-in modules.
  - *Avoid* falling back to a *"Create Admin / First-Run Setup"* screen when a bootstrap/status call fails due to a network error or 5xx proxy outage → *Prefer* a clear *"Server unreachable / Retry"* state.

---

## Blind Spot 2: Discoverability for First-Time Users

*Trigger: Whenever stripping chrome, borders, permanent buttons, or verbose text labels.*

- **Flag Invisible Triggers**: If core actions (add, edit, settings) live inside a quiet header tap or `•••` drawer, flag whether a first-time user looking at a *populated* view will know how to act — and propose subtle, zero-clutter cues (empty-state guidance, optional brief tour, tooltips, or clear `unmet_requirements` teasers).
- **Verify Visual Encodings Are Decodable**: Ensure thresholded displays, iconic action rows, and status pips remain understandable without a manual (`title`/`aria-label` tooltips + plain-language micro-explanations where needed).
- **Check First-Run Onboarding**: Ensure non-technical users and self-hosters can bootstrap the app without reading source code.

---

## Blind Spot 3: Ergonomics of Data Entry on Target Hardware

*Trigger: Whenever designing forms, navigation, scrolling, or auth on touchscreens, tablets, kiosks, or phones.*

- **Flag Typing-Heavy Flows**: Call out syntax strings (`"Name: Task"`), comma-separated lists, or pasting 120-character URLs on touchscreens → *Prefer* tap-first chips, toggles, multi-selects, or QR/LAN phone-companion entry.
- **Verify Physical Touch & Mobile Ergonomics**: Check `>= 44px` hit targets, nested scroll containment (`pan-x pan-y` vs. `pan-y`), accidental-tap protection, `inputmode` virtual keyboards, one-tap progression, and inline shared-screen approvals.
- *Full implementation spec*: [`../playbooks/touchscreen-kiosk.md`](../playbooks/touchscreen-kiosk.md).

---

## Blind Spot 4: Data Lifecycle, Concurrency, Security & Caching

*Trigger: Whenever designing persistence, background polling, auth, external fetches, PWAs, or static assets.*

- **Multi-Device Concurrency & Polling**:
  - *Avoid* whole-blob overwrites or blindly retrying HTTP `409` with stale local state → *Prefer* optimistic concurrency (`_updatedAt`/`409`), dirty-key/slot or 3-way merging, pausing polls on active inputs/drafts, and waking-PWA re-sync (`visibilitychange`/`pageshow`/`online`).
- **Time-Based Resets & Long-Term Growth**:
  - Ask early: *Midnight rollovers? Timezone source? History/audit retention? Automated rolling or one-click backups?*
- **Caching & Asset Parity**:
  - Verify `Cache-Control: no-store` on `/api/*`, client `fetch(..., { cache: "no-store" })`, `/api/` excluded from Service Worker cache, and `?v=N` / `ASSET_VERSION` / `CACHE_NAME` parity across all files.
- **SQLite, LAN Crypto & Self-Hosted Security**:
  - Check closing `@contextmanager` for SQLite FDs, `DB_LOCK` with PBKDF2 outside lock, strict CSP + `blob:` `window.open` without `noopener`, `TRUST_PROXY` + `Origin: null` rejection, plain-HTTP LAN `window.crypto.subtle` fallback, secret redaction (including error logs/messages), and LAN vs. public-internet docs.
- *Full implementation specs*: [`../playbooks/python-sqlite-docker.md`](../playbooks/python-sqlite-docker.md) and [`../playbooks/self-hosted-web-pwa.md`](../playbooks/self-hosted-web-pwa.md).
