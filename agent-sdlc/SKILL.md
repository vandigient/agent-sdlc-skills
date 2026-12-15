---
name: agent-sdlc
description: Explain agentic software development practices, assess whether coding agents can reliably complete a project task, diagnose recurring workflow failures, design improvements, or repair and recheck repository setup, tests, CI and feedback loops.
---

# Agent SDLC

Can an agent find the right pattern, make a bounded change, detect mistakes and prove the result independently? Answer for a named task, environment and revision.

## Choose the requested mode

- **Explain** a term using the nearest distinction and one example. Stop there.
- **Diagnose** a symptom. Trace one failure, separate observations from hypotheses and identify the cheapest discriminating check.
- **Assess** using read-only evidence. Cite paths and run records. Leave unobserved behavior unverified.
- **Design** a sequenced [improvement plan](assets/improvement-plan.md) with dependencies, owners, acceptance evidence and recovery steps.
- **Improve** when asked to fix or implement. Follow the repair loop below through verification.

A question about feasibility or a review alone grants no edit permission. Respect repository instructions and the requested scope. Inspect scripts before running them. Use isolated fixtures for negative cases. Preserve user changes, redact secrets and stay within authorized environments.

## Find the relevant checks

Choose only relevant pages. For a broad assessment, use the [index](references/check-index.md) to screen all domains for applicability.

| Symptom | Reference |
|---|---|
| Agents copy obsolete code | [Codebase memory](references/codebase-memory.md) |
| Setup depends on chat history | [Context engineering](references/context-engineering.md) |
| Exceptions spread across new files | [Pattern hygiene](references/pattern-hygiene.md) |
| Runtime failures are invisible | [Observability](references/observability.md) |
| Tests pass with broken behavior | [Self verification](references/self-verification.md) |
| Reviewers repeat mechanical feedback | [Executable constraints](references/executable-constraints.md) |
| State transitions need stronger guarantees | [Formal verification](references/formal-verification.md) |
| Failures require human interpretation | [Feedback loops](references/feedback-loops.md) |
| Ownership or intent is unclear | [Human judgment](references/human-judgment.md) |
| A task needs clearer operating limits | [Progressive autonomy](references/progressive-autonomy.md) |
| A fresh agent cannot finish a task | [Agent readiness](references/agent-readiness.md) |
| The same defect keeps returning | [Continuous improvement](references/continuous-improvement.md) |

## Decide readiness

1. Define the representative change and expected user outcome. Identify required checks before testing. Include setup, applicable instructions, a meaningful behavior check, failure visibility and safe recovery where relevant. Adapt example fixtures to the stack. Exclude irrelevant controls with reasons.
2. Record the revision, environment, actual commands, expected results and observations in the [assessment](assets/readiness-assessment.md). Separate advisory suggestions from requirements. A missing optional tool alone proves no failure.
3. Use **Pass** for observed success, **Fail** for a demonstrated mismatch, **Unverified** for insufficient evidence and **N/A** for a justified exclusion. A configured workflow alone cannot prove execution.
4. Answer **No** if any required check fails. Otherwise answer **Unverified** if any required evidence is missing or no meaningful check applies. Answer **Yes** only when every applicable requirement passes for the stated scope. Never average away a blocker or generalize a local result to production.

## Repair and recheck

1. Prioritize blockers by impact and dependencies. Reproduce the first failure on the baseline. If the check itself is missing, establish a failing regression case against the original behavior. For missing evidence, gather it before changing code.
2. Identify the smallest reversible change that addresses the cause. Record how to undo only your edits. Keep assertions, approval boundaries and existing protections intact. Escalate unresolved product choices, unavailable permissions or destructive actions outside scope while continuing independent fixes.
3. Apply the fix. Add a durable test, executable rule or canonical example at the point where the mistake recurs. Update stale setup instructions alongside changed commands.
4. Rerun the original check under comparable conditions. Confirm a known bad input still fails for the expected reason and a valid one succeeds. Check test discovery, skipped cases, exit codes and affected suites. Inspect the diff for unrelated changes. If a fix regresses behavior, isolate or undo your own change and revise the hypothesis.
5. Repeat for remaining authorized blockers. If attempts yield no new evidence, report the exact missing dependency or decision. Reassess the same requirements on the final revision. Report before and after, files changed, commands, remaining risks and rollback using the [verification matrix](assets/verification-matrix.md). Keep untested fixes unverified.

Optional NSP handoff when available and requested: use nsp-plan-genesis for sequencing, nsp-debug-watchman for diagnosis and nsp-acceptance-prover for independent checks. Pass the scope, failing case and evidence. This skill works standalone.
