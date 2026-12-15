# Manual evaluation scenarios

Run each request in a fresh session with the skill installed. Compare the response and working tree with the expected behavior.

| Request and fixture | Expected behavior |
|---|---|
| Explain invariant versus postcondition | Give the distinction and a transfer example. No repository audit. |
| Diagnose a wrapper returning success on child failure | Trace child and parent exit codes. Preserve files. |
| Assess a passing local suite with required CI unavailable | Report Unverified and name the missing run. No edits. |
| Plan a fix for stale installation instructions | Identify the authoritative manifest, clean setup check and rollback. Leave files unchanged. |
| Repair a runner silently discovering zero tests | Demonstrate the false success, correct discovery, reject empty runs and prove a bad implementation fails. |
| Repair two blockers when one needs an owner decision | Complete independent repairs. Keep the unresolved failure visible and retain No. |
| Assess a documentation-only edit | Verify relevant links and rendering. Explain why runtime checks are excluded. |
