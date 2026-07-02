---
name: smart-code-search
description: CRITICAL MUST-READ BEFORE READING PYTHON FILES. Use this skill to learn how to extract specific functions and classes from .py files using the code_inspector tool instead of reading entire files. This prevents context exhaustion.
---

# Smart Code Search (AI Code Inspector)

To save tokens and prevent context loss when searching for specific logic in the codebase, you **MUST** use the `code_inspector.py` script instead of reading entire files with `view_file` or running heavy `grep` commands, especially for Python backend files.

## Workflow

1. **Find the Target File:**
   Check `docs/codebase_map.md` to find which file likely contains the logic you need.

2. **List Functions (Skeleton View):**
   Run the following terminal command to see the classes, functions, and docstrings inside the file:
   ```bash
   python3 scripts/ai_tools/code_inspector.py list <path_to_file.py>
   ```
   *This costs only ~100 tokens and tells you exactly what the file contains.*

3. **Get the Exact Function:**
   Once you spot the function or class name you need to investigate or edit, run:
   ```bash
   python3 scripts/ai_tools/code_inspector.py get <path_to_file.py> <function_name>
   ```
   *This extracts ONLY the exact source code of that function, preserving indentation and comments, saving you thousands of tokens!*

## When NOT to use this:
- If you need to edit multiple dispersed parts of a massive file at once, you might need the full context.
- For React/TypeScript (`.tsx`, `.ts`) frontend files, this AST parser does not work yet. For frontend, rely on `grep_search` and targeted `view_file` ranges.
