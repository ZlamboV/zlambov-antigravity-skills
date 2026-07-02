---
name: database-hybrid-design
description: Defines standards for PostgreSQL database design. Use when creating SQLAlchemy models, configuring JSONB columns for flexible factory metadata, creating Alembic migrations, or defining Pydantic validations for database schemas.
---

# Database Design (Hybrid Schema)

## Strict Rules
* **MUST** model all core, globally shared entities (Users, Employees, Master Timesheets) using strict SQLAlchemy relational columns to preserve relational integrity.
* **MUST** utilize a single PostgreSQL `JSONB` column per table exclusively for factory-specific configurations or variable metadata payloads, preventing the need for continuous database migrations.
* **MUST** define a distinct Pydantic V2 model for every expected metadata structure. AI agents must not process raw Python dictionaries (`dict`) from `JSONB` columns in the application layer.
* **MUST** implement a custom SQLAlchemy `TypeDecorator` that accepts a Pydantic `BaseModel` class. The decorator must serialize the model to a JSON dictionary inside `process_bind_param` and deserialize it back into a validated model inside `process_result_value`.
* **MUST** handle Pydantic `ValidationError` exceptions gracefully during deserialization to protect the application from crashing if underlying database records become corrupted.
* **MUST** apply a GIN index (Generalized Inverted Index) to `JSONB` columns if the system architecture anticipates filtering, searching, or querying based on nested JSON keys.
* **MUST NOT** store data that requires strict foreign key relationships or referential integrity constraints inside a `JSONB` payload. Such data must be extracted into a normalized relational table.

## Reference Materials
For detailed conceptual explanations and code examples (TypeDecorator, GIN Index), see [REFERENCE.md](REFERENCE.md).
