---
name: git-micro-commits
description: Strict version control constraints for autonomous agents. Use when writing code, debugging, or committing to enforce safe rollbacks, prevent chaotic fix-forward loops, and ensure clean Git histories.
---

# Git Micro-Commits & Agentic Version Control

## Strict Rules
* **MUST (Rule 1 - Branch Isolation):** Never execute exploratory coding on the `main` or `master` branch. Always checkout an isolated feature branch or git worktree before modifying code.
* **MUST (Rule 2 - Atomic Micro-Commits):** Commit your work in extremely small, logically separated increments. Do not stage unrelated files. **Before executing `git commit`, you MUST run `python3 ~/.gemini/config/skills/git-micro-commits/scripts/commit_validator.py "feat: your message [AI-Assisted]"`. If the script returns `BLOCKED`, you must fix the issue.**
* **MUST (Rule 3 - The Three-Strike Protocol):** If a local test, compilation, or linter fails, you may attempt to fix it. If it fails **3 consecutive times**, you are mathematically forbidden from attempting a fourth "fix-forward". You MUST halt, execute a rollback to the last verified checkpoint (e.g., `git reset --hard`), and write a new implementation plan.
* **MUST (Rule 4 - Conventional Commits + Provenance):** All commit messages must follow the Conventional Commits specification (feat, fix, refactor, test, chore) and MUST explicitly include the suffix `[AI-Assisted]` in the header.
* **MUST (Rule 5 - History Hygiene / Squash):** Before opening a Pull Request or notifying the user that a major feature is complete, you must consolidate your noisy exploratory micro-commits using rebasing (e.g., `git reset --soft` or `git rebase -i`) to squash them into clean, production-grade commits.
* **MUST NOT (Rule 6 - No Remote CI Overload):** Do not automatically `git push` incremental micro-commits to a shared remote repository. Run your verification checks (linters, tests) locally in your worktree. Push only consolidated, verified branches.

For implementation details on the Three-Strike Protocol, Conventional Commit JSON tracking, and Rebase logic, see [REFERENCE.md](REFERENCE.md).
