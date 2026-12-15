# Formal verification

## 07.1 Invariant and postcondition

**Invariant** means a property preserved across reachable states. **Postcondition** means a guarantee after one operation.

**Say this to an AI**

> Model conservation of credits across transfers.

**Check** — The invariant holds within stated bounds and an incorrect debit yields a counterexample.

## 07.2 Safety property and liveness property

**Safety property** means a forbidden outcome never occurs. **Liveness property** means a required outcome eventually occurs.

**Say this to an AI**

> Separate duplicate completion from eventual completion.

**Check** — The model checks both claims with explicit fairness assumptions.

## 07.3 Model checking and property testing

**Model checking** means exploring a transition system. **Property testing** means sampling inputs against a rule.

**Say this to an AI**

> Record state limits and replay the shortest failing trace.

**Check** — The trace reproduces within the declared model. Report implementation coverage separately.
