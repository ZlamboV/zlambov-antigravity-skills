---
name: architecture-hexagonal
description: Establishes rules for Hexagonal Architecture (Ports & Adapters) and Modular Monoliths. Use when designing new modules, writing API routes, creating plugins for new factories, or restructuring imports.
---

# Architecture & Modularity (Ports & Adapters)

## Strict Rules
* **MUST** strictly isolate all modules by their bounded context (e.g., `core_hr`, `core_accounting`, `core_timesheets`). A domain module must never import models, services, or internal logic directly from another domain module.
* **MUST** enforce API-first communication for internal cross-module interactions. Modules must expose a `contracts.py` or `api.py` file. Internal communication must only occur through these explicit public facades.
* **MUST NOT** share database contexts, SQLAlchemy sessions, or ORM models across module boundaries. A module must retain exclusive ownership over its specific data.
* **MUST** use `import-linter` to enforce architectural boundaries. Every new module or plugin created must be accompanied by an update to the `.importlinter` configuration file.
* **MUST** implement factory parsers using the Plugin/Strategy pattern. The core defines an Abstract Base Class. The AI must write factory-specific adapters in isolated directories and register them using a class decorator to a centralized `PluginRegistry`.
* **MUST** utilize FastAPI's Dependency Injection system (`Depends`) at the routing layer to wire concrete infrastructure adapters to the abstract application ports before invoking the application services.
* **MUST NOT** allow infrastructure concerns (e.g., HTTP request objects, SQLAlchemy types, third-party library imports) to leak into the Domain or Application layers.

## Reference Materials
For detailed conceptual explanations and code examples (The Good Way vs The Bad Way), see [REFERENCE.md](REFERENCE.md).
