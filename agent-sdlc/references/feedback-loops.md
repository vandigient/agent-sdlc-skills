# Feedback loops

## 08.1 Reproducer and diagnosis

**Reproducer** means a sequence triggering a fault. **Diagnosis** means an explanation of its cause.

**Say this to an AI**

> Reduce the failing case while keeping the same error.

**Check** — The smaller case fails for the original reason.

## 08.2 Flakiness and retry

**Flakiness** means inconsistent outcomes under equivalent conditions. **Retry** means another attempt.

**Say this to an AI**

> Record seed and order before isolating shared state.

**Check** — Both orders pass repeatedly after isolation with retries disabled.

## 08.3 Exit status and diagnostic

**Exit status** means the process result code. **Diagnostic** means the explanation of a result.

**Say this to an AI**

> Propagate the child failure through the wrapper.

**Check** — A failing child makes the wrapper fail and identifies the failing step.
