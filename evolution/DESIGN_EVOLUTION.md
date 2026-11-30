# Design & Architecture Evolution Log

> **Purpose**: Checklists tell an LLM *what* to do; real before-and-after evolutions teach an LLM *taste* — the underlying judgment behind the Builder's preferences. Each entry below is distilled from real iterative software projects and explains **what changed, why it changed, and the durable lesson**.

---

## 1. Visual Systems: Multi-Theme Novelty → Purpose-Built Cohesion (Context-Dependent)
- **Before**: An ambient household wall dashboard thrived with 20 drop-in swappable themes (retro, sci-fi, hardware) for family fun. A subsequent learning/mastery application initially copied that 8–10 theme library.
- **After**: All 8–10 novelty themes were deliberately deleted from the learning app and replaced with **one readability-engineered visual system** (Light + Dark mode + 7 contrast-checked personal accent hues that never collide with invariant semantic state colors).
- **Why**: Through Steve Krug + BJ Fogg + Developmental Psychology lenses, theme-hopping in a focused learning tool became a novelty distraction that broke typography legibility and undermined consistent semantic state colors.
- **Durable Lesson**: Match visual strategy to product purpose. Ambient/personalization appliances benefit from drop-in themes; focused learning/productivity tools benefit from **one cohesive system + curated accents**.

---

## 2. Admin & Management UI: Parallel Builder Modals → Direct Manipulation ("One Surface, Not Two")
- **Before**: Early management hubs mirrored backend API endpoints 1-to-1: a separate `"Preview"` button, a `"Single | Pair"` mode toggle, a dedicated sign-off tab, and a parallel rollback builder card duplicating filters already on the main table.
- **After**: Eliminated parallel modals and mode toggles. Users filter the live table directly, check rows (*Selection IS Preview*), select up to 2 approvers from one multi-select (backend infers `single` vs. `pair` from count), and edit items inline via accordions inside the primary list.
- **Why**: *Don't Make Me Think* — users think in terms of the live items in front of them, not backend endpoints or enums. Seeing checked rows on the live table *is* the preview.
- **Durable Lesson**: Run the **Pre-Code Mechanical Test** ([`../core/design-philosophy.md`](../core/design-philosophy.md#4-direct-manipulation--ui-reduction-pre-code-mechanical-test)) before building any management UI.

---

## 3. Card Controls: Mode-Toggle Swapping & Double-Gate Tax → Spatial Stability & Vertical Banding
- **Before**: Clicking a top-level `Edit` toggle swapped text buttons into icon buttons in the same coordinates and forced a second `Edit` click on individual cards. Mixed text/icon buttons and inline alerts caused awkward wrapping across cards.
- **After**: Removed the global edit double-gate; placed compact equal-sized iconic actions (`✎`, `✓`, `🌐`, `🗑`) in one stable row; separated **identity**, **action row**, and **conditional alerts** into distinct full-width vertical bands; rendered all roles (Guides & Learners) with uniform cards distinguished by subtle role tags.
- **Why**: Teleporting controls breaks muscle memory; double-gating wastes clicks; segregating roles into separate lists creates unnecessary "us vs. them" friction.
- **Durable Lesson**: Keep controls spatially stable, never mix text and icon buttons in the same row, use predictable vertical bands, and unify structurally identical entities.

---

## 4. Complexity Management: Everything-at-Once → Frontier Progressive Disclosure
- **Before**: Opening a 150-item skill graph or full multi-day chore board presented every locked node, future task, and edit button simultaneously — creating visual overwhelm for first-time users.
- **After**: Defaulted the skill map to a calm **Frontier Horizon** (unlocked roots + 1-hop next silhouettes + collapsed upcoming portals + voluntary `Frontier ↔ Full Map` toggle with stable world coordinates so nothing jumps). Defaulted daily to-do views to **due-today only**, tucked edit/delete behind contextual drawers (`•••`), and started newly added widgets empty.
- **Why**: Calm initial focus builds momentum and immediate confidence (BJ Fogg) while keeping full power one click away (Steve Krug).
- **Durable Lesson**: Default to what is actionable *now*; disclose depth progressively without shifting spatial coordinates.

---

## 5. Code Structure: Growing Host Files → Modular Decomposition by Default
- **Before**: Early prototypes accumulated views and modals into large monolithic files (e.g., a 1,600+ line `admin-hub.js` or expanding `app.js`).
- **After**: Refactored into focused single-responsibility modules (7 dedicated Guide Hub modules, auto-discovered `public/extensions/*.js`, domain-specific backend `engine/` modules) communicating through explicit contracts and an event bus.
- **Why**: Small, self-contained modules are dramatically easier for both humans and LLMs to reason about, test, extend, and debug without regressions.
- **Durable Lesson**: **Default to Modular Architecture from day one** — never wait for a file to hit 1,000 lines before splitting it.

---

## 6. Terminology & Tone: Technical/Compliance Jargon → Plain, Respectful Language
- **Before**: Early iterations used terms like `Chores`, `Admin`, `Family` (hard-coded), and `Placement Quiz` — carrying school-test or compliance baggage and narrowing audience fit.
- **After**: Refined to `To-Do List`, `Guide`, `Team`, and `Level Check`, backed by Dr. Thomas Gordon's non-coercive framing (zero nagging/shaming copy) and universal generic framing.
- **Why**: Words shape how people feel about using a tool. Plain, respectful language lowers friction and makes personal tools usable by any household, co-op, or team.
- **Durable Lesson**: Audit copy for jargon, compliance framing, and unnecessary specificity before shipping.

---

## 7. Real-Hardware Ergonomics & Safety: Desktop Assumptions → Physical-Context Craft
- **Before**: Desktop-sized `24px` delete icons sat right next to check-off rows; typing 120-character `.ics` URLs on a wall tablet was painful; single-device saves risked clobbering concurrent mobile edits; inline scripts collided with strict CSP.
- **After**: Enlarged touch targets (`>= 44px` primary, `>= 34px` secondary), tucked row deletes behind edit mode or undoable trash, added QR-linked phone companion views (`/go.html`) and inline shared-screen PIN sign-off, added `_updatedAt` / `409` optimistic concurrency + dirty-slot merging + rolling/one-click backups, and standardized strict CSP + `?v=N` asset-version parity.
- **Why**: Personal software lives on real kitchen walls, phones in grocery stores, and offline field trips — not just `localhost` on a developer laptop.
- **Durable Lesson**: Always test mental models against the **physical device**, **multi-device concurrency**, and **5-year unattended longevity**.
