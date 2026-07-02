# Interaction UX (Reference)

## 1. The Matrix of Additive Interaction States
Interactive states must not overwrite each other. A user navigating via keyboard can arrive at a "Selected" item, requiring both "Selected" and "Focus" indicators simultaneously.

| State Category | Visual Channel Algorithmic Constraint | Temporal Transition Constraint |
| :--- | :--- | :--- |
| **Enabled (Default)** | Base component color, standard elevation shadow, 100% opacity. | Base render state. |
| **Disabled** | `opacity: 0.5`, `pointer-events: none`, desaturated palette. | Instantaneous application. |
| **Hover** | Alpha-channel black/white overlay altering contrast by 4% to 8%. | 150ms initiation delay, 200ms duration. |
| **Focus** | External outline ring with minimum 3:1 WCAG contrast ratio. | 0ms initiation delay, 100ms duration. |
| **Selected (Active)**| Persistent primary brand color fill, pronounced left-border indicator. | 0ms initiation delay, 200ms duration. |
| **Pressed** | Scale transform ($Scale = 0.98$), immediate shadow depth reduction. | 0ms initiation delay, 100ms duration. |

## 2. Persistent Context in Modular Navigation
When binding router state to navigation, apply a minimum of **two distinct visual indicators** (e.g., heavy contrasted background fill + solid vertical border) for accessibility. If navigation is collapsed to icon-only, force a tooltip after a 300ms hover delay.

## 3. The Friction Heuristic Matrix (Destructive Actions)
Friction is a vital safety mechanism. Do not use high-friction modals for low-stakes actions (causes "modal blindness").

| Action Profile (Reversibility + Complexity) | Friction Requirement | Algorithmic UI Implementation |
| :--- | :--- | :--- |
| **Reversible + High Frequency** | Zero Upfront Friction | Immediate execution + 5000ms "Undo Toast" notification. |
| **Reversible + Low Frequency** | Low Upfront Friction | Standard confirmation prompt or inline warning. |
| **Irreversible + High Complexity** | Maximum Mental/Physical Friction | Blocking modal requiring explicit typed confirmation (e.g., typing "DELETE"). |

## 4. Modal Architecture and Fitts's Law
The time required to rapidly move to a target area is a function of distance and width. Placing a destructive button immediately adjacent to a constructive button drastically increases the probability of a "fat-finger" slip.
* **Rule:** Spatially isolate destructive buttons from constructive buttons (far left vs far right).

## 5. Inline Error Validation
Never use post-submission validation for complex forms. Real-time validation must occur with:
1. Structural border change.
2. Immediate injection of a recognizable warning icon inside the input.
3. Highly specific helper text below the input detailing the exact constraint violated.
4. A subtle horizontal "shake" keyframe animation (max 300ms) to leverage evolutionary sensitivity to peripheral motion.
