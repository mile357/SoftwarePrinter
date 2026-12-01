---
name: ui-design
description: "Apply SoftwarePrinter UI/UX standards (Steve Krug, Content Not Chrome, Pre-Code Mechanical Test, spatial stability, and touch/hardware ergonomics) before designing, editing, or auditing any HTML, CSS, layout, component, or copy."
---

# UI Design Skill

> **Mandatory Load Gate**: Do **not** design or edit UI from this shim alone. Read the canonical spec(s) below before acting.

## 1. Load Canonical Specs
- **Always read**: [`../../core/design-philosophy.md`](../../core/design-philosophy.md)
- **If touchscreens, tablets, kiosks, or mobile companions are in scope**: [`../../playbooks/touchscreen-kiosk.md`](../../playbooks/touchscreen-kiosk.md)
- **If weighing visual-system trade-offs**: [`../../evolution/DESIGN_EVOLUTION.md`](../../evolution/DESIGN_EVOLUTION.md)

## 2. Execution & Verification Gates
1. Run the Pre-Code Mechanical Test and check Blind Spots 2 & 3 (`discoverability`, `hardware ergonomics`) from the loaded specs before editing.
2. If the Builder asked an open-ended UI/UX question, make **zero edits** and output trade-offs + recommendation first.
3. Verify strict CSP, WCAG contrast, and `python3 scripts/audit_baseline.py .` (if present).
