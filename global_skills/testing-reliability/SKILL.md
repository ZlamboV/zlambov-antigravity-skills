---
name: testing-reliability
description: Rules for writing reliable Unit and Integration tests for a modular architecture. Use when writing testing strategies, creating mocks, or setting up test coverage.
---

# Testing Reliability

## Strict Rules
* **MUST (Core Offline Isolation):** Execute tests targeting core domain logic utilizing purely in-memory objects or Mock Adapters. The core domain test suite must run offline.
* **MUST (Boundary Mocking):** Intercept and replace outgoing calls to external systems exactly at the adapter boundary. Do not mock internal implementation details within the System Under Test (SUT).
* **MUST (Maturity-Based Test Strategy):** Determine the testing strategy before writing code by applying these steps:
  1. **Check Codebase Maturity (Implicit):** Check if the target file or module you are modifying already has associated tests (e.g., `test_<module>.py`). If tests exist, you MUST follow the **TDD Workflow (Test-First)**.
  2. **TDD Workflow (Test-First):** Write the failing test first, then implement the minimal code, then refactor.
  3. **Rapid/MVP Workflow (Post-Facto):** If the module is brand new, or there are no existing tests in the project, you are allowed to build the prototype first. However, you MUST write integration/contract tests covering key execution paths before proposing the code for merge.
  4. **Clarification Safeguard:** If a task is critical but project maturity is ambiguous, you MUST explicitly ask the user: *"Should I write tests first (TDD) or prototype first (Post-Facto)?"*
* **MUST (Contract Testing):** Author explicit contract tests to govern internal module communications. Assert graceful handling of expected data and errors.

## Reference Materials
For detailed examples of testing via dependency overrides and In-Memory repositories, see [REFERENCE.md](REFERENCE.md).
