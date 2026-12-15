# Observability

## 04.1 Trace and log

**Trace** means linked operations for one request. **Log** means a recorded event.

**Say this to an AI**

> Propagate a synthetic request ID through the worker.

**Check** — One failed job can be traced back to its request without sensitive payloads.

## 04.2 Liveness and readiness probe

**Liveness** means whether a process is alive. **Readiness probe** means whether it can serve traffic.

**Say this to an AI**

> Exercise startup with a delayed test dependency.

**Check** — The process stays live while readiness waits for the dependency.

## 04.3 Metric and alert

**Metric** means a numerical measurement. **Alert** means a condition calling for attention.

**Say this to an AI**

> Count failed jobs separately from retries.

**Check** — One job failing after three attempts increments the failure count once.
