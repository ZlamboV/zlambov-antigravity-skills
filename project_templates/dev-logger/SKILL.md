---
name: dev-logger
description: Rules for maintaining the token-optimized modular development log (dev_log.md and docs/logs/).
---

# Modular Development Logging (Token-Optimized)

To prevent AI context loss and excessive token usage, this project uses a modular logging system. **NEVER dump large blocks of text directly into `docs/dev_log.md`.**

## 1. Structure

*   **`docs/dev_log.md` (The Index):** A lightweight index containing ONLY dates, short summaries (1-2 sentences), and markdown links to detailed files.
*   **`docs/logs/*.md` (The Details):** Small, focused markdown files containing the actual details of what was changed, why, and which files were affected.

## 2. Rules for Writing New Logs

Whenever you complete a feature, fix a bug, or finish a task:

1.  **Create a detailed log file:**
    *   Path: `docs/logs/YYYY-MM-DD_short_feature_name.md` (e.g., `docs/logs/2026-06-29_google_auth.md`).
    *   If it's a minor change, append it to the current day's file (e.g., `docs/logs/2026-06-29_minor_fixes.md`).
    *   Include:
        *   **Context/Why:** Why the change was made.
        *   **What changed:** Specific implementation details.
        *   **Affected files:** Bulleted list of modified files.
2.  **Update the Index:**
    *   Open `docs/dev_log.md`.
    *   Add a new entry to the top of the list in this format:
        `- **[YYYY-MM-DD]**: Short summary. [View Details](file:///.../docs/logs/YYYY-MM-DD_short_feature_name.md)`
3.  **Read ONLY what you need:**
    *   When searching for context, read `docs/dev_log.md` first.
    *   Then, use `view_file` ONLY on the specific detail files relevant to your task. Do not scan all logs.

## 3. One-by-One Task Workflow (Resilience)
If you are running a batch migration or processing multiple items (like git commits):
*   Process them STRICTLY one by one.
*   Record your progress in a state file (e.g., `migration_state.json` or `task.md`) after EACH item.
*   If your context window fills up or execution stops, the next agent must read the state file and continue from the exact same spot.
