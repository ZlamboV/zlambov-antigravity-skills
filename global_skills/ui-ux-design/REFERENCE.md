# UI/UX Mathematical Laws (Reference)

## 1. The Physics of Layered Shadows (Elevation)
Do not use a single flat shadow. Replicate physical light decay using three layers. In dark mode, do not just darken the shadow—increase the blur radius and reduce the alpha channel.

| Layer | Y-Offset | Blur Radius | Spread | Alpha (Light) | Alpha (Dark) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Layer 1 (Umbra) | +2px | 6px | -2px | 0.10 | 0.10 |
| Layer 2 (Penumbra) | +6px | 12px | -4px | 0.12 | 0.10 |
| Layer 3 (Ambient) | +12px | 30px | -8px | 0.22 | 0.18 |

*Implementation Note:* `box-shadow: 0 2px 6px -2px rgba(0,0,0,0.1), 0 6px 12px -4px rgba(0,0,0,0.12), 0 12px 30px -8px rgba(0,0,0,0.22);`

## 2. Modular Typographic Scales (Visual Hierarchy)
Do not use arbitrary font sizes. Use a geometric progression. For example, a Major Third (1.250) scale with a 16px base:

| Scale Level | Computed Size | Usage Designation |
| :--- | :--- | :--- |
| Step -1 | 12.80px | Metadata, Tooltips, Captions |
| Base (Step 0) | 16.00px | Primary Body Copy, Inputs |
| Step 1 | 20.00px | Section Subheadings, Cards |
| Step 2 | 25.00px | Primary Section Headers |
| Step 3 | 31.25px | Page Titles, Dashboards |

**Hierarchy via Luminance:** Achieve emphasis through color luminance dimming rather than making everything bold (`font-weight: 700`). Primary data points get high contrast (`Lc 75`), secondary metadata gets the same weight but lower contrast (`Lc 45`).

**Measure and Tracking:** 
- Max width (Measure): 60-75 characters (`max-w-prose` or `max-width: 65ch`).
- Line height: 1.5 - 1.6 for body copy; 1.1 - 1.2 for large headings.
- Tracking (Letter Spacing): Decreases as font size increases (e.g., `-0.02em` for headers, `+0.05em` for micro-copy).

## 3. Trust-Building Micro-Interactions (Error States)
- **Interim States:** Every async data fetch must possess a deterministic "loading" state (skeleton screens matching final layout geometry).
- **Graceful Errors:**
  1. Acknowledge and Reassure (Data is safe).
  2. Explain the Failure (Human-readable, non-technical).
  3. Deterministic Recovery (Actionable paths like "Try again").
- **Color Psychology:** Never use maximum saturation red (`#FF0000`). Generate desaturated, softer reds (e.g., `#EF4444`) mapped to `Lc 60` contrast against pastel backgrounds to subdue neurological threat responses.
