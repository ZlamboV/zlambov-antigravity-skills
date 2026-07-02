---
name: testing-reliability
description: Rules for writing reliable Unit and Integration tests for a modular architecture. Use when writing pytest tests, creating mocks (mocker/pytest-mock), or testing FastAPI routes with Dependency Injection.
---

# Testing Reliability

## Strict Rules
* **MUST** execute tests targeting core domain logic utilizing purely in-memory objects or explicitly defined Mock Adapters. The core domain test suite must be capable of running offline, entirely devoid of a running PostgreSQL instance.
* **MUST** deploy `pytest` fixtures in conjunction with the `pytest-mock` library (specifically the `mocker` fixture) to surgically intercept and replace outgoing calls to external systems or database repositories exactly at the adapter boundary.
* **MUST NOT** mock internal implementation details within the System Under Test (SUT). If testing a Timesheet Normalization service, do not mock the normalization function itself. Only mock the repository where data is persisted.
* **MUST** author explicit Contract Tests to govern internal module communications. If CoreAccounting consumes an interface exposed by CoreHR, the test suite must assert graceful handling of expected data and errors.
* **MUST** substitute production dependencies with mock services or in-memory repositories during end-to-end API testing by utilizing FastAPI's `app.dependency_overrides` dictionary attribute.

## Reference Materials
For detailed examples of testing via `dependency_overrides` and `In-Memory` repositories, see [REFERENCE.md](REFERENCE.md).
