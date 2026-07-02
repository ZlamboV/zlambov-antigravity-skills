---
name: security-constraints
description: Absolute, framework-agnostic security constraints to prevent LLM hallucinations from introducing OWASP Top 10 vulnerabilities. Use whenever generating code for backend APIs, databases, authentication, or execution contexts.
---

# Mathematically Constrained Secure Code Generation

## Strict Rules
* **MUST (Rule 1 - Absolute Parameterization):** Never use string concatenation, template formatting, or dynamic interpolation to build database queries, shell commands, or dynamic code evaluations. You are mathematically constrained to use only parameterized queries or strictly typed ORM methods to prevent Injection flaws (CWE-89, CWE-78).
* **MUST (Rule 2 - No Hardcoded Secrets):** Never generate plaintext passwords, API keys, cryptographic seeds, or high-entropy tokens directly in source code. All credentials MUST be fetched dynamically from environment variables or secure vaults (CWE-798).
* **MUST (Rule 3 - Safe Deserialization):** Never use unsafe dynamic execution or reflection-based deserialization (e.g., Python `pickle`, `eval()`, `exec()`, or Java `ObjectInputStream`) on untrusted input. Use strictly typed JSON or Protobuf schemas (CWE-502).
* **MUST (Rule 4 - XSS Prevention):** Never reflect user-controlled variables directly into HTML, DOM, or UI templates. Always apply context-aware output encoding or strict sanitization pipelines (CWE-80).
* **MUST (Rule 5 - Default-Deny Access Control):** Every API endpoint or data retrieval function must explicitly enforce Object-Level Authorization (prevent IDOR). You cannot assume an authenticated user has the right to access an object simply by providing an ID.
* **MUST (Rule 6 - Anti-Hallucination Dependency Check):** Never invent or hallucinate third-party libraries. If you are importing an external package, you must be 100% certain it exists in the standard public registry (e.g., PyPI, npm) to prevent "slopsquatting" and malware execution.

For deeper architectural definitions and vulnerability taxonomies, see [REFERENCE.md](REFERENCE.md).
