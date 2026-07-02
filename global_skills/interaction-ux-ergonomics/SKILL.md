---
name: interaction-ux-ergonomics
description: Strict psychological and cognitive laws for Interaction UX design. Use when building interactive components, state management, forms, validations, and defining animations or transitions.
---

# Interaction UX Ergonomics (Agent Constraints)

## Strict Rules
* **MUST (Rule 1 - Additive States):** Visual states (Hover, Focus, Selected, Pressed) are additive, not destructive. Do not overwrite a `.selected` class background with a `:hover` pseudo-class. Hover should apply an alpha-channel overlay to shift luminance.
* **MUST (Rule 2 - Focus & Keyboard):** Never use `outline: none` without providing a custom, highly visible focus ring (min 2px width, 4px offset, 3:1 contrast ratio against the background). Focus and Hover must remain visually distinct.
* **MUST (Rule 3 - Form Complexity):** Count the input fields in a generated form. If the count exceeds 15, you must programmatically enforce Progressive Disclosure (wizards, accordions, or 'Advanced Options' toggles) to prevent cognitive overload.
* **MUST (Rule 4 - The Friction Matrix):** Score UI actions based on severity. 
    * For *Reversible + High Frequency* actions (e.g., removing a list item), execute immediately without a modal and provide a 5000ms non-blocking "Undo Toast". 
    * For *Irreversible + High Complexity* actions (e.g., deleting a database record), enforce a blocking modal requiring typed confirmation.
* **MUST (Rule 5 - Fitts's Law Modal Spacing):** In confirmation modals, the primary constructive button (Save/Confirm) and the secondary destructive button (Cancel/Delete) must be spatially separated on opposite sides of the container (e.g., far left vs far right). Destructive buttons must be visually downgraded (text links or outlined).
* **MUST (Rule 6 - Temporal Micro-Interactions):** 
  * **Pressed states:** 100ms duration (immediate).
  * **Hover states:** 150ms delay before initiating (prevents chaotic "flash" effects when scanning), 200ms duration.
  * **Easing:** Asymmetric (fast in, slow out) to mimic physical momentum.
* **MUST (Rule 7 - Inline Error Validation):** Do not wait for a full form submit to validate. Use inline validation with 4 steps: Structural border change, warning icon injection, specific helper text, and a max 300ms horizontal "shake" animation on the input field.

## Reference Materials
For detailed matrices of Additive Interaction States, the Friction Matrix, and deeper psychological reasoning, see [REFERENCE.md](REFERENCE.md).
