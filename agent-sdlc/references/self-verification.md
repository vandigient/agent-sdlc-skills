# Self verification

## 05.1 Test oracle and fixture

**Test oracle** means the source of expected behavior. **Fixture** means controlled input or initial state.

**Say this to an AI**

> Derive expected totals from the specification independently.

**Check** — A deliberately wrong total fails the assertion.

## 05.2 Smoke test and regression test

**Smoke test** means a quick critical path check. **Regression test** means a check for a specific past fault.

**Say this to an AI**

> Add a save and reload case for empty titles.

**Check** — The old bug fails the case and a valid title still persists.

## 05.3 Test discovery and coverage

**Test discovery** means which tests the runner finds. **Coverage** means which code those tests exercise.

**Say this to an AI**

> Make the runner fail when the target suite is empty.

**Check** — The expected test names run and an empty selection exits nonzero.
