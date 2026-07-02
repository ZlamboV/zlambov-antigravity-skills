# Agentic Version Control (Reference)

## 1. The Three-Strike Protocol (Rollback Matrix)
Autonomous agents frequently enter frantic "fix-forward" loops, destroying their workspace when tests fail. The Three-Strike protocol forces a deterministic reset to prevent code corruption.

```text
1. Edit Code -> Run Tests
2. If Pass -> git commit
3. If Fail -> Increment Error Strike
4. If Strike < 3 -> Diagnose and Edit
5. If Strike == 3 -> HALT. Execute `git reset --hard` to last verified state. Re-evaluate plan.
```

## 2. Conventional Commit Formatting
All exploratory and consolidated commits must follow this strict structure to ensure auditability:
```text
<type>(<scope>): <short description> [AI-Assisted]

<Intent of the change>
<Files accessed and tests executed>
```
*Example:* `feat(auth): implement token exchange and boundary tests [AI-Assisted]`

## 3. Consolidation via Interactive Rebase
Autonomous workflows generate massive version control traffic. You must clean up before pushing.

**Exploratory Git History (High-frequency, noisy):**
- `C001: feat(auth): init token exchange [AI-Assisted]`
- `C002: fix(auth): resolve null pointer in exchange handler [AI-Assisted]`
- `C003: test(auth): verify expired token boundary conditions [AI-Assisted]`

**Consolidated Git History (Clean, production-grade rebase):**
- `Unified: feat(auth): implement token exchange and boundary tests [AI-Assisted]`

Use `git rebase -i` or soft resets to squash history locally.

## 4. AST-Gated Commits (Intent Boundaries)
Do not include random formatting changes or out-of-scope edits in a feature commit. If assigned to modify `auth.ts`, do not stage unrelated changes in `db.ts`. Review the `git diff --staged` carefully before committing to ensure the semantic scope strictly matches your implementation plan.
