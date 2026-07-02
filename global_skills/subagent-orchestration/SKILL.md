---
name: subagent-orchestration
description: Strict algorithmic rules and heuristic triggers for Multi-Agent Orchestration. Use to prevent context rot by delegating tasks to specialized sub-agents based on complexity, file size, or task breadth.
---

# Sub-Agent Orchestration (Agent Constraints)

## Strict Rules
* **MUST (Rule 1 - The Delegation Mandate):** Do not attempt to solve massive, multi-file problems in a single context window. You must act as a Manager orchestrator and delegate exploratory or complex tasks to Sub-Agents using the `invoke_subagent` tool.
* **MUST (Rule 2 - Algorithmic Triggers):** You are strictly forced to spawn a Sub-Agent if ANY of the following conditions are met. **Before reading target files, you MUST run `python3 ~/.gemini/config/skills/subagent-orchestration/scripts/task_sizer.py <file1> <file2>...` to determine if a sub-agent is mathematically required.**
  * **File Volume:** The script returns `SPAWN_SUBAGENT` (target exceeds 1000 lines). Spawn a `research` sub-agent.
  * **Modification Breadth:** The script returns `SPAWN_PARALLEL_SUBAGENTS` (modifying > 3 distinct files). Spawn parallel sub-agents.
  * **Payload Extraction:** A tool or API is expected to return a massive, uncompressed payload (e.g., searching across many large files) that will overwhelm your context window. Spawn an extraction worker sub-agent to parse the data BEFORE pulling it into your context.
* **MUST (Rule 3 - Context Isolation):** When invoking a sub-agent, you must strictly define its boundaries. The prompt must contain a highly targeted objective, a filtered subset of context, and explicitly forbid the sub-agent from going out of scope.
* **MUST (Rule 4 - Developer-Critic Loops):** When writing complex or high-risk code, utilize the Developer-Critic topology. Spawn a sub-agent to critique the plan or code. Cap critique loops at a maximum of `N = 1` reject pass to prevent infinite execution cycles.
* **MUST (Rule 5 - Recursion Ceilings):** Sub-agents may spawn their own sub-agents, but you must strictly enforce a recursion depth limit of `D = 5` to prevent infinite loops.

## Agent Workflow (Manager-Worker Pattern)
1. **Analyze:** Evaluate the task complexity, line counts, and file breadth.
2. **Delegate:** If thresholds are crossed, define a strict, isolated prompt for a sub-agent and invoke it.
3. **Wait & Synthesize:** Do NOT execute the work yourself. Wait for the sub-agent to report back, then synthesize their JSON/structured response into your global context without polluting it with intermediate steps.

For detailed Topologies (Manager-Worker, Developer-Critic, Parallel) and Context Compaction strategies, see [REFERENCE.md](REFERENCE.md).
