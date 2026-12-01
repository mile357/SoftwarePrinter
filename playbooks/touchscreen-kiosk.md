# Playbook: Touchscreens, Wall Kiosks & Mobile Companions

> **Load when**: Designing or building interfaces used on wall-mounted tablets, shared touchscreens, or companion phones.
> Complements universal UX principles in [`../core/design-philosophy.md`](../core/design-philosophy.md).

---

## 1. Wall-Mounted Touchscreens & Tablets

- **Glanceable Hierarchy**: Large, high-contrast typography legible from across a room; daily-use content only on the default canvas.
- **Touch Hit Targets**:
  - Primary controls, PIN keys, nav buttons, and main actions: **`>= 44px`**.
  - Secondary touch icons (e.g., chip remove, inline toggles): **`>= 34px`** minimum (never `24px` targets next to check-off rows).
- **Scroll Containment Without Breaking Swipes**:
  - *Avoid* single-axis `touch-action: pan-y` on nested scroll containers inside a horizontal scroller (it blocks horizontal tablet swiping).
  - *Prefer* `overscroll-behavior-y: contain` paired with `touch-action: pan-x pan-y` on nested scroll containers to stop accidental browser pull-to-refresh while preserving horizontal swipes.
- **Accidental-Tap Protection**:
  - Lock layout editing, resizing, and destructive deletes inside contextual drawers (`•••`), explicit edit/wireframe modes, or undoable trash cans so casual scrolling never deletes live data.
- **Ambient Polish**:
  - Use **Screen Wake Lock** for always-on displays and optional gentle idle attract modes after inactivity to surface below-the-fold items.

---

## 2. Mobile & Tablet Data-Entry Ergonomics

- **Avoid Typing-Heavy Inputs on Touchscreens**:
  - Flag syntax strings (e.g., `"Name: Task"`), comma-separated lists (awkward punctuation shifting), or pasting 120-character URLs on a wall screen.
  - Replace with tap-first chips, toggles, multi-selects, or quick-pick lists.
- **Smart Virtual Keyboards & Fast Flows**:
  - Set `inputmode="decimal"` or `inputmode="numeric"` on numeric fields.
  - Use one-tap progression for multi-step questions and quick timestamp/date editing instead of wrestling awkward native date/time pickers.

---

## 3. Shared Screens, Phone Companions & Offline Reality

- **Shared-Screen Inline Approvals**:
  - Use inline PIN/approver modals so a reviewer or Guide can endorse an action directly on the active device without logging the current user out.
- **QR-Linked Phone Companion Pattern**:
  - Pair wall kiosks with a QR-linked mobile view (e.g., `/go.html`) for pocket tasks (grocery checklists with an offline copy) and for pasting long URLs or editing catalogs from a phone/laptop on the same LAN.
- **Offline Printable Worksheets**:
  - When users go off-grid (workshops, field trips, camping), prefer clean, CSP-safe printable worksheets over over-engineering complex offline write queues.
