---
name: cloud-native-scalability
description: Architectural laws for stateless horizontal scaling, system resilience (Circuit Breakers/Retries), and Kubernetes resource limits. Use when designing high-load APIs, microservices, or deployment manifests.
---

# Cloud-Native Scalability & Resilience (Agent Constraints)

## Strict Rules
* **MUST (Rule 1 - Absolute Statelessness):** Never write code that stores client session context, user credentials, or transactional state in local application memory or disk. All state must be managed via client-side tokens (JWTs) or a distributed cache (Redis) to allow Horizontal Pod Autoscaling (HPA) without data loss.
* **MUST (Rule 2 - Proxy-Pool Database Connections):** In autoscaling environments, never configure application pods to connect directly to a physical database instance. All connections must route through a centralized proxy pool (e.g., PgBouncer) to prevent connection starvation during scale-up events.
* **MUST (Rule 3 - Circuit Breakers on External Calls):** Never execute a synchronous HTTP/RPC call to an external service without wrapping it in a Circuit Breaker pattern. If the downstream service fails, the circuit must open and fail-fast to prevent cascading thread starvation.
* **MUST (Rule 4 - Exponential Backoff with Jitter):** Never write retry loops with immediate or static delays. You must mathematically implement Bounded Exponential Backoff with a Minimum Floor Jitter. You are strictly forbidden from retrying client/business errors (HTTP 400-404, 422).
* **MUST (Rule 5 - Kubernetes Resource Limits):** Never generate a Kubernetes Deployment or Pod manifest without explicit `requests` and `limits` for CPU and Memory. Memory limits must never exceed 2.5x of memory requests to prevent OOM-Kills and scheduler starvation.

For mathematical backoff formulas and connection pooling details, see [REFERENCE.md](REFERENCE.md).
