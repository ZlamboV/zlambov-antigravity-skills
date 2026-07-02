# Scalability & Resilience (Reference)

## 1. Resilience Patterns
### A. Circuit Breaker States
- **CLOSED:** Normal operation.
- **OPEN:** Failure rate threshold exceeded (e.g., 50% over 100 calls). Fast-fails incoming requests.
- **HALF_OPEN:** Trial phase to check if the downstream service has recovered.

### B. Bounded Exponential Backoff with Jitter
To prevent "thundering herd" server crashes, implement Full Jitter with a minimum Floor:
`Delay = Floor + random(0, min(MaxDelay - Floor, BaseDelay * 2^attempt))`
- **Floor:** 100ms
- **BaseDelay:** 500ms
- **MaxDelay:** 30000ms
- **Retryable Errors:** 408, 429, 502, 503, 504.
- **Non-Retryable:** 400, 401, 403, 404, 422.

## 2. Multi-Tenant Database Isolation
When using PgBouncer in transaction-pooling mode, session variables can leak between tenants. 
If setting a tenant context in PostgreSQL, you must scope it strictly to the current transaction:
```sql
-- The 3rd parameter 'true' means it resets after the transaction commits/rolls back
PERFORM set_config('app.current_tenant_id', tenant_uuid::text, true);
```

## 3. Kubernetes Resource Provisioning
- **CPU:** Allocate requests near the 80th percentile of typical workloads. CPU limits throttle execution, they do not crash the container.
- **Memory:** Memory over-allocation results in unrecoverable OOM-Kill crashes. Enforce a strict limit ratio: `Limit <= 2.5 * Request`.
- **Guaranteed QoS:** For latency-critical stateful engines, set `Memory Request == Memory Limit` and `CPU Request == CPU Limit`.
