---
name: devops-infrastructure-laws
description: Strict rules for generating infrastructure-as-code, database migrations, and deployment scripts to prevent destructive AI actions. Use when writing Terraform, Kubernetes manifests, SQL schema changes, or CI/CD pipelines.
---

# DevOps & Infrastructure Governance (Agent Constraints)

## Strict Rules
* **MUST (Rule 1 - Deterministic Migrations Only):** Never execute raw DDL (Schema changes) directly via a database shell in production. All schema changes must be generated as deterministic, version-controlled migration files (e.g., Flyway, Alembic) that pass static analysis.
* **MUST (Rule 2 - Non-Blocking Database Locks):** You are mathematically forbidden from generating migration scripts that acquire long-running restrictive locks on production tables:
  * Always use `CREATE INDEX CONCURRENTLY`.
  * Never use `ALTER COLUMN TYPE` directly (use the Expand-Contract/Blue-Green pattern).
  * Always explicitly set `lock_timeout = '1s'` before executing DDL.
* **MUST (Rule 3 - Safe IaC State Management):** Never generate scripts containing direct physical destruction commands (like `terraform state rm`, `terraform destroy`, or `kubectl delete namespace`). Use declarative removal blocks (e.g., `removed {}` in Terraform >= 1.7) to safely unmanage resources without physical deletion.
* **MUST (Rule 4 - Policy-as-Code Compliance):** When generating Infrastructure as Code, assume an Open Policy Agent (OPA) will intercept it. Ensure you do not mark critical resources (DB instances, S3 buckets, VPCs) for deletion, or the CI pipeline will mathematically block your execution.
* **MUST (Rule 5 - Containerized Sandboxing):** Never write shell scripts that rely on host-level OS dependencies or bypass application proxies. Assume all execution happens in an ephemeral, locked-down MicroVM or gVisor sandbox with restricted network egress.

For detailed migration rules and IaC patterns, see [REFERENCE.md](REFERENCE.md).
