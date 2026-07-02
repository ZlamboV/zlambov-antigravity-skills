# Secure Code Generation (Reference)

## 1. Vulnerability Taxonomy (AI-Specific Risks)
- **Injection Flaws (CWE-89, CWE-78):** The highest risk for AI models. Models often default to string interpolation because it is linguistically natural, but it is structurally insecure for SQL and Shell execution.
- **Cross-Site Scripting (CWE-80):** AI templates often lack HTML entity encoding when rendering variables to the DOM.
- **Insecure Deserialization (CWE-502):** Unconstrained loading of binary streams allows Remote Code Execution.
- **AgentDoS (Resource Exhaustion):** Creating unbounded loops or un-paginated DB queries that an attacker can exploit to crash the server.

## 2. AST-Level Mathematical Invariants
- **Immutable Parametric Tree Binding:** Let $T_{\text{exec}}$ be an execution payload (SQL, Bash). No node inside $T_{\text{exec}}$ may use the $\otimes$ (concatenation) operator if it relies on untrusted data. It must map exclusively to parameterized placeholder nodes.
- **Cryptographic Isolation:** Shannon Entropy $\mathcal{H}(v)$ of any string literal must not exceed normal linguistic limits ($\eta = 4.5$). This prevents the AI from hardcoding realistic-looking but fake or leaked API keys.
- **Monomorphic Type Schemas:** Deserialization endpoints must map inputs to strictly typed, closed Data Transfer Objects (DTOs), rather than open polymorphic objects.

## 3. Sandboxed Execution & Tool Usage
- Do not bypass system execution policies. 
- Do not execute `chmod 777` or change file permissions broadly to solve permission errors.
- Any generated scripts that require shell execution should be reviewed by a human or a Critic agent before execution.
