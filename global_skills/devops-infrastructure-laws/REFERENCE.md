# DevOps & Infrastructure Governance (Reference)

## 1. Database Locking Laws (The 5 Constraints)
Relational databases lock sequentially. Bad AI migration code will cause Connection Pool Exhaustion and bring down the application.

1. **Adding Indexes:** `CREATE INDEX CONCURRENTLY` (Prevents SHARE lock blocking).
2. **Setting NOT NULL:** Split into two steps:
   - `ALTER TABLE t ADD CONSTRAINT c CHECK (col IS NOT NULL) NOT VALID;` (Instant metadata change)
   - `ALTER TABLE t VALIDATE CONSTRAINT c;` (Non-blocking validation)
3. **Changing Column Types:** Use the Expand-Contract (Blue-Green) Pattern. Add new column, deploy code to dual-write, backfill asynchronously, then drop the old column.
4. **Foreign Keys:** Use `NOT VALID` first, then `VALIDATE CONSTRAINT`.
5. **Mandatory Timeouts:** Always prepend DDL with:
   ```sql
   SET lock_timeout = '1s';
   SET statement_timeout = '5s';
   ```

## 2. Infrastructure as Code (IaC) Guardrails
- **Terraform Removal:** Instead of manual `terraform state rm`, use the declarative block to prevent accidental cloud destruction:
```hcl
removed {
  from = aws_db_instance.replica
  lifecycle {
    destroy = false
  }
}
```
- **OPA Rego Policies:** Modern organizations enforce policies that block the deletion of `aws_db_instance` or `aws_vpc`. Do not generate Terraform plans that attempt to destroy these resources.

## 3. Network Egress and Zero-Trust
Autonomous agents operate in Zero-Trust Sandboxes (MicroVMs / gVisor).
- Do not write code that assumes it can make arbitrary raw socket calls to the internet.
- Ensure all package managers (`npm`, `pip`, `cargo`) use standard HTTP/SOCKS5 proxies as injected by the environment.
- Attempts to bypass proxy rules or exfiltrate data will result in kernel-level `Operation not permitted` errors.
