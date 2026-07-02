# Context Window Optimization (Reference)

## 1. The Tripartite Memory Hierarchy
To prevent context rot and silent truncation, memory must be separated into three distinct scopes:

### A. Project-Level Instructions (`AGENTS.md` / `CLAUDE.md`)
- **Scope:** Root of the project.
- **Content:** Highly condensed. Contains only a 1-sentence project summary, critical unbreakable invariants, and links to deeper documentation.
- **Rule:** Never put exhaustive documentation here. It consumes tokens on every request.

### B. The Pointer Index System (`MEMORY.md`)
- **Scope:** Factual, long-term memory.
- **Content:** A Table of Contents mapping domain descriptions to file paths (e.g., `Authentication -> memory/auth.md`).
- **Rule:** Do not dump facts into `MEMORY.md`. It is a write-protected index. Fetch the sub-file when needed.

### C. Episodic Session Logs (`memory/YYYY-MM-DD.md` or `docs/dev_log.md`)
- **Scope:** Chronological history of actions.
- **Content:** Summaries of what the agent did, why decisions were made, and debugging attempts.
- **Rule:** Offloading conversation history to these logs allows the active context window to be flushed during long tasks without losing track of progress.

## 2. Progressive Disclosure in Tooling
- **Server-Side Filtering:** If an API returns massive JSON payloads (e.g., 2000 tokens), use projection/filtering tools to strip unrequested keys before returning the data to the LLM.
- **Computation Offloading:** Never use the LLM to sort, filter, or aggregate massive datasets. Use specific backend tools (e.g., `count_open_issues()`) to perform the computation at zero token cost.
- **Pagination:** Data must be returned in constrained pages (10-20 items). The agent must explicitly evaluate if fetching the next page is necessary.

## 3. Separating Planning from Implementation
- **The Planning Loop:** Research the codebase and produce a concise implementation plan.
- **Context Flush:** Eliminate the research conversation history.
- **The Execution Loop:** Provide the fresh implementation context with only the finalized plan and the exact files it needs to edit. This prevents early context from diluting the final code generation.
