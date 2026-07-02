---
name: context-memory-management
description: Strict algorithmic workflow for optimizing LLM token usage, maintaining persistent memory, and utilizing progressive disclosure. Use when starting ANY task to save up to 70% of context tokens.
---

# Context & Memory Management (Agent Constraints)

## Strict Rules
* **MUST (Rule 1 - Progressive Disclosure):** Never load full API schemas, massive documentation files, or raw database dumps into context upfront. Always rely on indexed search, pagination, or server-side filtering first.
* **MUST (Rule 2 - Semantic Targeting):** Before reading raw source files for a new task, always utilize codebase summarization, AST parsing, or targeted searches to locate files. Do not blindly read entire directories or execute brute-force `grep` commands without a narrowed scope.
* **MUST (Rule 3 - The Pointer Index System):** Never dump all facts into a single chronological file. Maintain `MEMORY.md` strictly as a Write-Protected Pointer Index (a Table of Contents). When you need historical or architectural context, read `MEMORY.md` to find the exact domain file path (e.g., `memory/auth_logic.md`), then read *only* that specific file.
* **MUST (Rule 4 - Context Compression / Error Loops):** If you are stuck in a recursive error/debugging loop and the conversational context window fills up with tracebacks, you must pause, write a summary of your current state and failed attempts to `task_plan.md` (or a scratchpad), and initiate a context reset/flush to clear your memory before continuing.
* **MUST (Rule 5 - Episodic Logging):** Upon completing a task, you must leave a condensed summary in a timestamped daily log (`docs/dev_log.md` or `memory/YYYY-MM-DD.md`).
* **MUST (Rule 6 - Fact Consolidation):** If a task resulted in a new architectural decision or invariant (e.g., a specific way to handle DB migrations), you must update the specific domain memory file and, if it's a new domain, update the root `MEMORY.md` index.

## Agent Workflow (The 5 Phases)
When starting a task, you must algorithmically follow this sequence:
1. **Bootstrapping:** Read only the minimal project invariant files (e.g., `AGENTS.md` or `CLAUDE.md`).
2. **Global Orientation:** Request/generate a semantic map of the codebase to locate specific target files.
3. **Factual Memory Recall:** Read the `MEMORY.md` index -> Fetch only the specific domain memory file relevant to the task.
4. **Planning & Execution:** Write a strict plan to `task_plan.md` (or similar scratchpad). Execute only the needed file modifications.
5. **State Consolidation:** Extract new facts, log your actions to the episodic log, and update domain files if necessary to prevent future amnesia.

For deep implementation details on the Tripartite Memory Hierarchy, see [REFERENCE.md](REFERENCE.md).
