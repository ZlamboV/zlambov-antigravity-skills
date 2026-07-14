---
name: clean-code-solid
description: Establishes standards for clean code, strict typing, and SOLID principles. Use when writing any new Python or TypeScript code, creating DTOs, application services, or designing UI JSON configurations.
---

# Clean Code & SOLID

## Strict Rules
* **MUST (Single Responsibility):** Adhere completely to the Single Responsibility Principle (SRP). A function, class, or module must have one, and only one, reason to change.
* **MUST (Explicit Typing):** Apply explicit, rigorous type hints to every function signature, variable declaration, and class property.
* **MUST (DRY - Don't Repeat Yourself):** Before implementing any helper, utility, or formatting logic, you MUST run a project-wide search (`grep_search`) for existing equivalents. All shared logic must be placed in a centralized folder (e.g., `utils/` or `helpers/`). Do not write duplicate utility functions.
* **MUST (KISS - Keep It Simple, Stupid):** Avoid premature optimizations and unnecessary layers of abstraction. Do not create wrapper classes or interfaces if a simple, well-typed function can achieve the goal.
* **MUST (Dependency Inversion):** High-level modules must depend on abstractions (interfaces, abstract classes, or protocols), not concrete implementations. Pass external resources (database handlers, API clients, filesystems) as parameters (Dependency Injection) rather than instantiating them inside the module.
* **MUST (Layers Segregation):** Use Data Transfer Objects (DTOs) to validate and ferry data between transport layers and the business domain. Never leak transport contexts (e.g., raw Request/Response models) into domain services.
* **MUST NOT** employ "magic strings" or hardcoded logic blocks for condition checking. Use `Enum` classes or centralized constant definitions.

## Reference Materials
For detailed examples of layer segregation, DTO usage, and Low-Code JSON schemas for React, see [REFERENCE.md](REFERENCE.md).
