---
name: clean-code-solid
description: Establishes standards for clean code, strict typing, and SOLID principles. Use when writing any new Python or TypeScript code, creating DTOs, application services, or designing UI JSON configurations for new factories.
---

# Clean Code & SOLID

## Strict Rules
* **MUST** adhere completely to the Single Responsibility Principle (SRP). A function, class, or module must have one, and only one, reason to change.
* **MUST** apply explicit, rigorous type hints to every function signature, variable declaration, and class property. In Python, use the `typing` module exhaustively. In TypeScript, map all data structures to explicit interface or type definitions.
* **MUST** utilize Data Transfer Objects (DTOs) constructed via Pydantic (`BaseModel`) to validate and ferry data between the Controller (FastAPI Router) and the Application layer (Service Classes).
* **MUST NOT** allow raw Request objects, FastAPI transport context, or raw SQLAlchemy ORM entities to traverse deeper into the business domain logic.
* **MUST NOT** employ "magic strings" or hardcoded logic blocks for condition checking. Factory identifiers, status states, and configuration keys must be declared using `Enum` classes or centralized constant definitions.
* **MUST** implement UI variability in the React frontend utilizing a Low-Code JSON configuration engine. Never generate custom imperative React component trees for new factory plugins; output a JSON object describing the UI fields, constraints, and dependencies.

## Reference Materials
For detailed examples of layer segregation, DTO usage, and Low-Code JSON schemas for React, see [REFERENCE.md](REFERENCE.md).
