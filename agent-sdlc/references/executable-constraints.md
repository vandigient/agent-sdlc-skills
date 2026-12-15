# Executable constraints

## 06.1 Schema and business rule

**Schema** means the shape of allowed data. **Business rule** means a domain requirement on its meaning.

**Say this to an AI**

> Validate shape before comparing booking dates.

**Check** — Malformed data and reversed dates fail for distinct reasons.

## 06.2 Lint rule and merge gate

**Lint rule** means a static diagnostic. **Merge gate** means a required condition for merging.

**Say this to an AI**

> Wire the established lint command into the review workflow.

**Check** — A fixture violation fails the job and a clean sample passes. Verify required status separately.

## 06.3 Type check and runtime check

**Type check** means static compatibility analysis. **Runtime check** means validation during execution.

**Say this to an AI**

> Validate untyped input at the boundary.

**Check** — Invalid external data is rejected even when compilation succeeds.
