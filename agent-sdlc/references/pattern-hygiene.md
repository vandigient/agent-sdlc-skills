# Pattern hygiene

## 03.1 Suppression and exemption

**Suppression** means a disabled diagnostic. **Exemption** means an approved exception with a reason.

**Say this to an AI**

> Limit the exception to the legacy line and record its owner.

**Check** — The adjacent invalid example still triggers the rule.

## 03.2 Generated code and source of truth

**Generated code** means output derived from inputs. **Source of truth** means authoritative editable input.

**Say this to an AI**

> Move the correction into the generator template.

**Check** — Regeneration preserves the fix and a second run has no diff.

## 03.3 Drift and variation

**Drift** means gradual divergence from intent. **Variation** means a deliberate local difference.

**Say this to an AI**

> Compare duplicate validators on shared fixtures.

**Check** — Both agree on common inputs and document intended differences.
