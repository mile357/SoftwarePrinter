# UI/UX Design Philosophy

> **Guiding Spine**: **Steve Krug's *Don't Make Me Think***.
> Every screen, control, and word exists to let the user accomplish their real-world intent effortlessly — without decoding jargon, hunting through parallel control panels, deciphering visual clutter, or second-guessing what a click will do.

---

## 1. The Krug Foundation (Why Every Rule Below Exists)

When evaluating any UI decision, filter it through these core Krug principles:

1. **Self-Evident Over Self-Explanatory**: A user should understand what a screen is and what they can do on it at a glance, without reading instructions. If a feature needs a paragraph of explanation or a mode-selector wizard, the design is too complex.
2. **Omit Needless Words — and Needless Chrome**: Every extra label, border, drop shadow, divider, or button steals attention from the actual content. Cut ruthlessly, then check for first-time discoverability ([`blind-spots.md`](blind-spots.md#blind-spot-2-discoverability-for-first-time-users)).
3. **Design for Scanning, Not Reading**: Establish clear visual hierarchy, predictable vertical bands, and strict alignment so the eye lands immediately on what matters.
4. **Respect Conventions & Muscle Memory**: Never move, swap, or teleport controls in place. Keep interactions predictable and low-friction.
5. **Preserve the User's Goodwill**: Never punish exploration, never destroy work silently, never force unnecessary clicks ("double-gate tax"), and never nag or lecture through UI copy.

---

## 2. "Content, Not Chrome" (Minimalist, High-Signal Interfaces)

- **Everyday Views Show Daily-Use Content Only**:
  - Ruthlessly eliminate visual clutter, redundant buttons, verbose labels, heavy borders, drop shadows, and permanent admin controls.
  - Configuration, destructive actions (`✕` remove), resizing, and layout management belong tucked away inside **contextual drawers (`•••`)** or dedicated modes (e.g., *Customize Layout* wireframe mode).
- **Quiet Until Triggered**:
  - Keep default views calm: no permanent bulk-selection checkboxes, no permanently expanded filter trays, and no empty-state history cards cluttering the screen.
  - Reveal filtering or bulk-action trays via a single contextual trigger (e.g., `Filter`).
- **Start Clean**:
  - Newly created user containers/widgets should start cleanly empty (with a brief, helpful cue) rather than pre-filled with fake sample clutter once the app is in real use.

---

## 3. Subtle Visual Encoding Over Verbose Labels

- Encode information through **typography, scale, spatial proximity, iconography, and meaningful thresholds** rather than cluttered text captions:
  - *Example*: `36° ──── 52° ── 58° ☀` instead of `"Low: 36° | Current: 52° | High: 58°"`.
  - *Example*: Hide `0%` precipitation until rain chance crosses a meaningful threshold (e.g., `> 33%`).
  - *Example*: Show a compact progress pip (`1/2`) or dotted proposed-progress arc directly on a node instead of a multi-line status banner.
- **Invariant Semantic Colors**:
  - Reserve semantic state colors (e.g., emerald = proficient/success, gold = mastered/mentor, amber = pending/warning, crimson = lockout/danger) strictly for meaning — personal accent colors must never collide with semantic states, and contrast must be checked automatically (WCAG AA/AAA).

---

## 4. Direct Manipulation & UI Reduction (Pre-Code Mechanical Test)

**Run this mechanical test BEFORE writing any UI code.** If a proposed UI violates any of these rules, redesign it before implementing:

1. **Never Mirror Backend Endpoints or Enums 1-to-1 in the UI**:
   - If an API has a `/preview` endpoint or a `single | pair` enum, do **not** reflexively build a `"Preview"` button or a `"Single / Pair"` mode toggle. Ask: *What is the user's actual mental action?*
2. **One Surface, Not Two**:
   - Never build a parallel "builder" card, separate management tab, or modal that repeats filtering/navigation the main screen already shows.
   - **Operate directly on the live surface**: edit inline inside accordions on the main list; filter and check rows directly on the live ledger/table.
3. **Selection IS Preview**:
   - When users filter a live table and check rows (with *Select All*), the visible checked set **is** the dry-run preview. It eliminates redundant preview chrome and provides natural deliberate verification before a concise final confirmation (e.g., `"Rollback X sign-offs affecting Y learners?"`).
4. **Data Shape Over Artificial Modes**:
   - Replace explicit mode toggles with natural multi-value inputs. Example: a single multi-select allowing up to 2 approvers, where the backend infers `single` vs. `pair` from the selection count.
5. **Iconic Controls With Tooltips**:
   - Favor crisp, equal-sized iconic controls (`✎`, `✓`, `🌐`, `🗑`, `↻`, toggle switches) with accessible `title` / `aria-label` tooltips over wide, noisy text-button bars.

---

## 5. Spatial Stability, Predictable Banding & Zero Double-Gate Tax

- **Never Teleport or Swap Controls in Place**:
  - Never swap one set of buttons for a different set of buttons in the same coordinates when toggling a mode (especially replacing text buttons with icon buttons in the same spot). It destroys muscle memory and spikes cognitive load.
- **Zero Double-Gate Tax**:
  - Never force a two-step edit gate (`Edit` at the top of the screen → reveals a second `Edit` button on a card).
  - When card actions are compact, equal-sized icons (`✎`, `✓`, `🌐`, `🗑`), keep them directly accessible in one stable row.
  - **Never mix text buttons and same-size icon buttons in the same action row.**
- **Predictable Full-Width Vertical Banding**:
  - Separate distinct information layers on a card into clean, full-width vertical bands — for example:
    1. **Identity band** (`Name` + subtle role tag + level/status)
    2. **Iconic action band** (equal-sized icons in a stable row)
    3. **Conditional alert band** (full-width banner when present, e.g., `1 Level Check Pending`)
  - Nothing wraps awkwardly or shifts neighboring cards out of alignment.
- **Strict Visual & Typographic Alignment**:
  - Match optical sizing, baselines, and grid alignment across columns, headers, cards, and internal panes. If two elements sit across from each other in a header or multi-column grid, their sizes and baselines must intentionally match.
- **Uniform Entity Representation**:
  - Represent uniform entities (e.g., Guides and Learners, or Admins and Members) with the **same card structure** distinguished by subtle role tags — rather than segregating one group into a separate, hidden list or "us vs. them" portal.

---

## 6. Progressive Disclosure & Calm Complexity

- **Show the Frontier, Not the Whole Overwhelming Graph**:
  - For complex spaces (skill trees, multi-step systems, large catalogs), default to a calm, inviting **Frontier** view (what is actionable now + 1-hop next silhouettes + collapsed upcoming portals), with a voluntary toggle to the **Full View**.
  - **Stable World Coordinates**: Toggling between Frontier and Full view — or unlocking a new portal — must never cause existing items to jump around the screen.
- **Due-Now / Relevant-Now Defaults**:
  - In daily operational views (to-dos, schedules, focus lists), default to what is actionable *today* or *right now*, tucking future/archived/history views into secondary tabs or drawers.
- **Read-Only Where Write Is High-Friction**:
  - Don't build a clunky editor for data users already maintain cleanly elsewhere (e.g., read-only `.ics` calendar sync delivers 95% of value with 5% of friction compared to an OAuth two-way calendar editor on a wall tablet).

---

## 7. Visual Systems & Theming Strategy

Choose the visual system strategy deliberately based on the **purpose of the product**:

- **Focused Productivity, Learning, or Mastery Apps → One Cohesive Visual System**:
  - Prefer a **single, readability-engineered visual system** with Light and Dark modes plus a curated set of contrast-checked personal accent hues (that never collide with semantic state colors).
  - *Why*: Novelty theme-hopping (10+ sci-fi/retro skins) creates distraction, fragments typography/legibility, and breaks consistent semantic color meaning.
- **Ambient / Household / Personalization-First Appliances (e.g., Wall Dashboards) → Drop-In Theme Engine**:
  - When personalization is part of the joy, use a clean CSS-token contract (`public/themes/<id>/theme.json` + `theme.css`) strictly scoped under `[data-theme-id="<id>"]` with automatic WCAG contrast adjustment (`ensureReadableOnSurface`) and strict preservation of core layout/scroll mechanics.
- **Zero-Flash First Paint**:
  - Load base tokens synchronously (or apply cached theme tokens pre-paint via an early boot script) so dark/light modes never flash white on reload.

---

## 8. Respect the Physical Form Factor

Always design explicitly for the physical devices in use:

- **Wall-Mounted Touchscreens / Tablets**:
  - Glanceable typography legible from across a room.
  - Generous hit targets (`>= 44px` for primary controls, PIN keys, nav buttons; `>= 34px` minimum for secondary touch icons).
  - Accidental-tap protection (lock layout/delete behind drawers or wireframe mode; use `overscroll-behavior-y: contain` and `touch-action: pan-x pan-y` on nested scroll containers — avoid single-axis `pan-y` inside horizontal scrollers, which blocks tablet swiping).
  - Ambient polish where helpful (e.g., Screen Wake Lock, gentle idle attract mode after inactivity).
- **Shared-Screen Workflows**:
  - Support inline PIN/approver modals so a reviewer/guide can sign off directly on the active device without logging the current user out.
- **Phone Companions & Offline Reality**:
  - Pair kiosk/desktop tools with QR-linked mobile companion views for tasks that belong in your pocket (e.g., grocery store checklist with offline copy, pasting long URLs from phone clipboard).
  - Where users go off-grid (workshops, camping, travel), provide clean, CSP-safe **printable worksheets** rather than over-engineering complex offline sync queues.

---

## 9. Copy, Tone & Human-Centered Framing

- **Plain, Universal Human Language**:
  - Prefer warm, everyday words over technical or bureaucratic jargon (e.g., *Guide* over *Admin*, *Team* over *Family* when generalizable, *Level Check* over *Placement Quiz*, *To-Do List* over *Chores*).
- **Respectful, Non-Coercive Voice** *(Dr. Thomas Gordon — P.E.T./T.E.T.)*:
  - Frame features around user capability, freedom, and self-trust — never compliance, nagging, shaming, lecturing, or authoritarian power-over language.
- **Honest Celebration ("Shine")** *(BJ Fogg)*:
  - Concentrate visual warmth and emotional reward on **real progress and completed actions**, not on clicking settings or novelty UI chrome.
- **Safe, Reassuring Recovery**:
  - Use concise, specific confirmations for bulk/destructive actions (`"Rollback 4 sign-offs affecting 2 learners?"`), and back deletions with undo, trash cans, or soft-archives whenever possible.
