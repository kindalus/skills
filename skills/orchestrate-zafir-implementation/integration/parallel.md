# Early work on a dependent slice

This exception applies only to explicitly authorised parallel work. It changes when preparation and Step 5.5 can start for the specified dependencies. It never changes Z3, I6 or the official meaning of `done`.

## Eligibility

Use normal Zafir timing unless an explicit user decision covers early work under `PRECEDENCE.md` Rule 1. Permission to run independent slices concurrently is insufficient. Reuse an existing decision within scope. Record its scope and limits in the applicable decisions, slice specification and register note. Keep mandatory restrictions and project controls.

Slice B depends on slice A. Slice C depends on B. Check all direct and indirect dependencies of B. Apply these conditions to each unfinished dependency A.

- A passed the complete Step 5.6 gate on a reproducible commit. Verify its ID, tree, commands, environment and evidence. A pending queue request, focused pass or uncommitted result is insufficient.
- A has no unfinished upstream dependency. A provisional B cannot release C.
- The decision covers the shared dependency and the intended action. Both slices are eligible for parallel work. Check capacity, ownership, collisions, actual consumers and independent review. Count provisional execution against the same limit. Apply the Zafir rule for two Transversal slices. They must have separate domains and no shared function. A dependency exception never waives a write collision.
- The team can isolate the change. Exclude unresolved product, contract, safety, migration and compliance decisions. If integration is immediate, prefer ordinary admission.

## Preparation and provisional execution

1. Record each dependency commit ID and tree ID in the brief. These IDs identify the pinned inputs.
2. Identify the approval, owner and stop conditions.
3. Check that B is ready for preparation. Compare the behaviour of the pinned inputs with current main.
4. Prepare B. Keep provisional code out of main.
5. If the user authorised only preparation, stop here.

### Start provisional implementation

1. Obtain explicit user approval of the specification for B.
2. Confirm the separate Phase 1 commit for B on main.
3. Recheck the pinned evidence after this commit. If A needs a new gate, pause B until A passes again.
4. Check all admission conditions except the authorised dependency wait and its related readiness flag. Any other blocker prevents early execution.
5. Preserve `dependsOn` in the authoritative register. Keep `implementable.value = false`. Record the reason.
6. Record `PROVISIONAL` only in the operational brief.
7. Create an isolated branch for B at its Phase 1 `base`.
8. Merge the pinned inputs into that branch. Stop if an unexpected conflict occurs.
9. Reconcile records by ID. Keep provisional Phase 2 commits on the branch for B. Do not publish the combined branch. Do not mark B as officially admitted.
10. Start Step 5.5 for B within the approved scope. Stop before B's Step 5.6 or Step 5.7, whichever comes first.

### Monitor the pinned inputs

Pause the affected work if any of these conditions applies.

- The dependency branch points to a different commit.
- A check fails.
- A review finding invalidates the result.
- The owner cancels the work.
- The evidence is uncertain.

Preserve the work. Notify the Slice Lead. Check all inputs again before you resume.

## Formal admission

1. Wait for every dependency to be officially `done`. A rejected or abandoned dependency requires a plan decision. Never remove it automatically.
2. Verify that main contains every pinned commit. If one is missing, quarantine the provisional branch. Preserve the work for reassessment. Never merge rejected history into main.
3. Compare the pinned inputs with the integrated result. Check indirect consumers, dependencies and contract changes. Update B by merging current main. Reconcile records by ID and obtain independent review of integration changes.
4. Apply the Zafir freshness rules. Correct technical differences within scope. Run the affected tests again. Return changed scope, behaviour, scenarios or contracts to Step 5.4. Return architecture changes to Step 3.1 first.
5. Recompute readiness on the authoritative register. Keep one Slice Lead. Count B once during the transition. Repeat [admission](../SKILL.md#admission). Only after `ADMIT` or `ADMIT WITH NOTES` may B resume the selected route. Use the actual result of B for verification and review. Never use the gate result of A as proof for B.
