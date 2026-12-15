# Check index


## [Codebase memory](codebase-memory.md)

- 01.1 Canonical example / Historical precedent — A new handler follows the supported API.
- 01.2 Decision record / Change log — A reader can explain when direct writes are allowed.
- 01.3 Deprecation / Removal — New callers use the replacement while supported clients still work.

## [Context engineering](context-engineering.md)

- 02.1 Instruction scope / Precedence — The agent selects the correct package command and explains why.
- 02.2 Bootstrap / Build — A fresh workspace reaches the first test without private hints.
- 02.3 Repository map / Dependency graph — Every named path resolves and the trace matches imports.

## [Pattern hygiene](pattern-hygiene.md)

- 03.1 Suppression / Exemption — The adjacent invalid example still triggers the rule.
- 03.2 Generated code / Source of truth — Regeneration preserves the fix and a second run has no diff.
- 03.3 Drift / Variation — Both agree on common inputs and document intended differences.

## [Observability](observability.md)

- 04.1 Trace / Log — One failed job can be traced back to its request without sensitive payloads.
- 04.2 Liveness / Readiness probe — The process stays live while readiness waits for the dependency.
- 04.3 Metric / Alert — One job failing after three attempts increments the failure count once.

## [Self verification](self-verification.md)

- 05.1 Test oracle / Fixture — A deliberately wrong total fails the assertion.
- 05.2 Smoke test / Regression test — The old bug fails the case and a valid title still persists.
- 05.3 Test discovery / Coverage — The expected test names run and an empty selection exits nonzero.

## [Executable constraints](executable-constraints.md)

- 06.1 Schema / Business rule — Malformed data and reversed dates fail for distinct reasons.
- 06.2 Lint rule / Merge gate — A fixture violation fails the job and a clean sample passes. Verify required status separately.
- 06.3 Type check / Runtime check — Invalid external data is rejected even when compilation succeeds.

## [Formal verification](formal-verification.md)

- 07.1 Invariant / Postcondition — The invariant holds within stated bounds and an incorrect debit yields a counterexample.
- 07.2 Safety property / Liveness property — The model checks both claims with explicit fairness assumptions.
- 07.3 Model checking / Property testing — The trace reproduces within the declared model. Report implementation coverage separately.

## [Feedback loops](feedback-loops.md)

- 08.1 Reproducer / Diagnosis — The smaller case fails for the original reason.
- 08.2 Flakiness / Retry — Both orders pass repeatedly after isolation with retries disabled.
- 08.3 Exit status / Diagnostic — A failing child makes the wrapper fail and identifies the failing step.

## [Human judgment](human-judgment.md)

- 09.1 Acceptance criterion / Preference — An evaluator can test the keyboard requirement without choosing a theme.
- 09.2 Review owner / Approver — The documented approval path matches current project policy.
- 09.3 Escalation / Notification — The request names the conflict, consequences and blocked action.

## [Progressive autonomy](progressive-autonomy.md)

- 10.1 Capability / Authorization — The plan stays within granted scope even with broader tools.
- 10.2 Sandbox / Dry run — Only the isolated store changes and production remains untouched.
- 10.3 Rollback / Compensation — Previous behavior returns and existing fixture records remain readable.

## [Agent readiness](agent-readiness.md)

- 11.1 Baseline / Target — The report distinguishes preexisting failures from new ones.
- 11.2 Reproducibility / Portability — Two clean runs discover the same required cases.
- 11.3 Blocker / Evidence gap — Each finding cites a failure or names the missing evidence.

## [Continuous improvement](continuous-improvement.md)

- 12.1 Root cause / Symptom — Correcting the rule restores assets on a fresh build.
- 12.2 Leading indicator / Lagging indicator — Both measures include time windows and denominators.
- 12.3 Corrective action / Preventive action — A second broken link fails validation before publication.
