# Sub-Agent Orchestration (Reference)

## 1. Algorithmic Delegation Triggers
| Trigger Category | Metric Threshold | Designated Target Sub-Agent |
| :--- | :--- | :--- |
| **AST Complexity** | Cyclomatic Complexity `V(G) > 10` | Editor Sub-Agent (restricted toolset) |
| **File Volume** | Line Count `L > 1000` lines | Viewer / Research Sub-Agent (read-only) |
| **Modification Breadth** | Target File Set size `B > 3` | Parallel Coding Sub-Agents |

## 2. Specialized Topology Architectures

### A. Manager-Worker Topology
- **Usage:** Repository refactoring, architectural changes, multi-step planning.
- **Constraints:** The Manager is restricted from executing code directly, keeping its context clean. It delegates heavily to specialized workers.

### B. Developer-Critic Topology
- **Usage:** Targeted bug fixing, code optimization, and formatting.
- **Constraints:** The Critic operates in its own context window to prevent bias. Review iteration caps are strictly set to `N = 1` reject pass before mandatory escalation to prevent infinite "ping-pong" loops.

### C. Parallel Execution Topology
- **Usage:** Independent codebase exploration, security scanning, multi-file linting.
- **Constraints:** Agents run concurrently on non-overlapping subproblems. Use slight launch delays to prevent API rate-limiting.

## 3. Context Compaction (Folding)
When a sub-agent completes a task, the intermediate steps (shell traces, file reads, syntax errors) must be discarded. The sub-agent must return a highly condensed, structured "gist" (a summarized JSON or markdown report) back to the main orchestrator, keeping the parent's context completely clean and focused on high-level goals.
