---
name: ui-ux-design
description: Strict mathematical laws and cognitive ergonomic constraints for UI/UX design. Use when writing frontend code, styling React components, defining CSS, or architecting user interfaces to ensure a premium, modern SaaS aesthetic (e.g., Stripe, Monobank).
---

# UI/UX Mathematical Laws (Agent Constraints)

## Strict Rules
* **MUST (Rule 1 - Spatial Modulo):** Enforce the 8-point (or 4-point) grid system. Every dimension (margin, padding, gap, height, width) must mathematically evaluate to `value % 4 == 0` or `value % 8 == 0`. Never use arbitrary pixels (e.g., 15px, 22px).
* **MUST (Rule 2 - Concentric Radius):** Dynamically calculate nested border radii using the formula `Inner Radius = max(0, Outer Radius - Padding)`. Use CSS variables like `calc(var(--outer-radius) - var(--padding))`. Do not assign identical arbitrary rounded classes to both parent and child.
* **MUST (Rule 3 - Light Physics Elevation):** Simulate depth using a comma-separated array of at least 3 shadow layers (Umbra, Penumbra, Ambient) with exponentially growing blur and decaying opacity. Apply a negative spread (e.g., `-2px`) to the tightest Umbra layer to prevent muddy halos.
* **MUST NOT (Rule 3.1):** Never animate the `box-shadow` property directly on hover. To maintain 60fps, animate `transform: translateY()` and `opacity` on shadow-bearing pseudo-elements.
* **MUST (Rule 4 - APCA Contrast):** Evaluate contrast using the Advanced Perceptual Contrast Algorithm (APCA). Standard text requires minimum `Lc 60`, primary interactive elements `Lc 75`, and structural dividers exactly `Lc 15`. 
* **MUST NOT (Rule 4.1):** Pure black (`#000000`) and pure white (`#FFFFFF`) are strictly forbidden. Use soft, tinted grays and off-whites to reduce ocular fatigue.
* **MUST (Rule 5 - Cognitive Load):** Implement progressive disclosure. A primary data view (like a table) is mathematically constrained to a maximum of 6 variables. Secondary data must be nested within drawers, modals, or tooltips. 
* **MUST (Rule 5.1 - Grid Aesthetics):** Omit all vertical borders in data grids. Use `Lc 15` horizontal dividers only. Enforce `font-variant-numeric: tabular-nums` for quantitative metrics. Right-align numbers; left-align text. Center alignment is forbidden in tables.
* **MUST (Rule 6 - UI Hexagonal Compliance):** Architect the frontend using Ports and Adapters. Visual components must never execute data fetching directly. Data must be sanitized and validated (e.g., Zod/Pydantic) in an Infrastructure Adapter before reaching the UI component.

## Reference Materials
For detailed parameter mapping of shadows (Table of Umbra/Penumbra/Ambient), typographic scaling ratios (Major Third), and Hexagonal UI concepts, see [REFERENCE.md](REFERENCE.md).
