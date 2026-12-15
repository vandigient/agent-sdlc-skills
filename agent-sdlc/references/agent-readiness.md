# Agent readiness

## 11.1 Baseline and target

**Baseline** means the observed starting state. **Target** means the desired outcome.

**Say this to an AI**

> Capture the original command and expected result before editing.

**Check** — The report distinguishes preexisting failures from new ones.

## 11.2 Reproducibility and portability

**Reproducibility** means repeatability from recorded inputs. **Portability** means operation across different environments.

**Say this to an AI**

> Repeat setup from an isolated checkout with recorded versions.

**Check** — Two clean runs discover the same required cases.

## 11.3 Blocker and evidence gap

**Blocker** means an observed impediment. **Evidence gap** means a missing observation.

**Say this to an AI**

> Separate a failed build from an unavailable remote check.

**Check** — Each finding cites a failure or names the missing evidence.

## Reading the evidence

- **Positive control** — a known good case that should pass. Run a valid sample to detect a checker that rejects everything.
- **Negative control** — a deliberately invalid case that should fail. Confirm the intended assertion fires.
- **False positive** — a checker flags a valid change. Add the valid example to the regression suite before narrowing the rule.
- **False negative** — a checker misses a defect. Preserve the missed input as a failing example before expanding detection.
