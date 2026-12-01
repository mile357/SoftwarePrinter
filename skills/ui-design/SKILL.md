---
name: ui-design
description: "Apply SoftwarePrinter UI/UX standards (Steve Krug, Content Not Chrome, Pre-Code Mechanical Test, spatial stability, and touch/hardware ergonomics) before designing, editing, or auditing any HTML, CSS, layout, component, or copy."
---

# UI Design Skill

Use this workflow whenever designing, modifying, or auditing any user-facing interface, layout, component, visual system, or UI copy.

## Procedure

1. **Load Canonical Reference**: Read [`../../core/design-philosophy.md`](../../core/design-philosophy.md).
   - If the target includes touchscreens, tablets, kiosks, or mobile companions, also read [`../../playbooks/touchscreen-kiosk.md`](../../playbooks/touchscreen-kiosk.md).
   - If weighing a major aesthetic trade-off (e.g., multi-theme vs. cohesive system), also scan [`../../evolution/DESIGN_EVOLUTION.md`](../../evolution/DESIGN_EVOLUTION.md).
2. **Run the Pre-Code Mechanical Test (Before Editing)**:
   - Reject 1-to-1 backend endpoint/enum mirroring (`Preview` buttons, artificial `Single / Pair` toggles).
   - Enforce *One Surface, Not Two*, *Selection IS Preview*, *Data Shape Over Modes*, and *Spatial Stability* (never teleport or swap buttons in place).
   - Check *Zero Double-Gate Tax* and *Content, Not Chrome* (everyday views show daily-use content only; admin/destructive actions stay inside contextual drawers).
3. **Check UI Blind Spots**:
   - **Discoverability (Blind Spot 2)**: Would a first-time user looking at a *populated* view know how to act without a manual?
   - **Hardware Ergonomics (Blind Spot 3)**: `>= 44px` touch targets, tap-first controls over typing syntax strings, safe nested scroll containment (`pan-x pan-y`), and `inputmode`.
4. **Co-Architect Pause**: If the Builder asked an open-ended UI/UX question, make **zero edits** and present trade-offs + recommendation first.
5. **Verify**: Ensure strict CSP compliance (no inline `<script>` or `on*=` attributes), WCAG contrast, and `scripts/audit_baseline.py` pass.
