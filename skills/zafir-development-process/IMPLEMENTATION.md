# Implementation — Steps 5–6

Follow [SKILL.md](SKILL.md). Use [Terms](TERMS.md#terms) for process vocabulary and [Status register](STATUS-REGISTER.md#how-the-process-writes-the-register) for state changes.

## Step 5 — Implement a slice

Follow [Preparation](PREPARATION.md) for Steps 5.1–5.4. Refine the spec only while `specifiable.value` is `true`.

Before Step 5.5, confirm that:

- The user approved the applicable slice spec.
- The authoritative register shows `implementable.value` as `true`.
- The [freshness check](PREPARATION.md#just-in-time-and-freshness) passed.
- The integrator confirmed the applicable [admission requirements](CONCURRENCY.md#admission).

Start the slice branch at `base`. Create Phase 2 commits on that branch. Process scenarios sequentially within each slice.

Follow the [commit sequence](SPEC-LAYOUT.md#commit-sequence) and include the required [commit trailers](STANDING-RULES.md#commit-identification). For projects with the `lite` profile, apply [Lite exceptions](SPEC-LAYOUT.md#lite-project-exceptions) only when their conditions hold.

### 5.5 Plan, write the slice's tests, then implement one test at a time

For an investigation, follow the [investigation procedure](SLICE-DISCIPLINE.md#investigations) in place of Stages 1–3, including RED, GREEN and refactoring. Follow the [Phase 2 commit rules](SPEC-LAYOUT.md#phase-2--implementation). Continue with Steps 5.6 and 5.7 in the applicable order.

For an implementation slice, complete the three stages of Step 5.5 in order. Verify each stage before continuing.

#### Stage 1 — Plan

Use the delivery package when required. Otherwise, use the approved slice spec.

Record the implementation plan in the slice spec. List the tasks, scenarios and tests for each task, and the permitted changes. Order tasks by dependency, then by risk.

For a single task, one line is sufficient if the spec already defines the scope and scenarios. Identify the task, link each scenario to its tests and reference the permitted changes. For example, `T1 | S1 -> test_empty_list | Scope: section 2`.

**Check.** Each test corresponds to a scenario. Each scenario belongs to a task.

Include the plan in the first Phase 2 commit. Use the plan to [resume Stage 3 of Step 5.5](STATUS-REGISTER.md#reading-the-register).

#### Stage 2 — Write all the slice's tests (the RED)

The first Phase 2 commit can contain the skeleton, test plumbing or tests. Also include the plan and the required register updates, including `base`, `evidence.commits` and `nextAction`. The technical limits below permit mandatory documentation and register updates. In later Phase 2 commits, include the register only when it changes.

**1. Contract skeleton**

Create a skeleton only for new types or signatures at the approved seams. Declare the interfaces specified in the slice spec.

Make each unimplemented operation report an explicit not-implemented error without side effects. Never return a successful result from the skeleton.

Adapt eligible tests, fakes and stubs under [M1](#mechanical-amendment-classes) so the code compiles. M1 does not authorise production changes.

Commit the skeleton separately in Phase 2.

**2. Test plumbing**

Add test plumbing only if the fixtures prevent tests from reaching the target operation. Keep the target behaviour fail-closed.

Examples include in-memory data setup, test state snapshots and restoration, and hooks that load the initial facts. A test-only bridge can reach existing code while a new constructor still fails closed.

Commit only the required test plumbing in one Phase 2 commit. The task that implements the constructor must remove any bypass and add a test that fails if the bypass remains.

**3. Test battery**

Reuse existing dependencies. For unavailable dependencies, write the complete [contract test suites](SLICE-DISCIPLINE.md#contracts-and-placeholders) first. Write tests at the approved seams for every planned scenario.

Run the complete test battery. Record each result in the RED log.

| Result | Meaning | Action |
|---|---|---|
| Causal red | The assertion fails because the required behaviour is missing. | Keep the result as the initial proof. |
| Wrong red | The test cannot compile or fails for an unrelated reason. | Identify and correct the cause. Run the test again. |
| Non-causal | The test setup still cannot reach the target operation. | Keep the test. Obtain causal proof at the applicable green step. |
| Already green | The test passes before implementation. | Record the result. Obtain causal proof at the applicable green step. |

**Check.** The log classifies every test. No wrong red remains. Where an impact map applies, use the results to confirm the map.

Commit the test battery and RED log together in Phase 2. Exclude production behaviour from this commit.

#### Stage 3 — Turn the tests green one at a time

Follow the plan. Work on one failing test or a small group of related failing tests at a time.

1. For an unavailable dependency, first implement the simplest placeholder that passes the contract suite.
2. Make the smallest correct change that makes the selected tests pass.
3. Verify that the selected tests and all previously passing tests pass.
4. Complete the causal proof for each fact covered by this change.
5. Commit the production changes as a Phase 2 green step, subject to the project profile exception below. Combine related green steps only when they form one logical change.

Connect related impact map points in batches. You may also group mechanical M1 changes. Check each change against the class limits.

**Causal proof**

A causal failure followed by a pass proves the tested fact. Do not repeat that proof with an omission mutant.

If a fact lacks its own causal failure, use one omission mutant:

1. Temporarily omit the behaviour that the test must detect.
2. Verify that the test fails for the expected reason.
3. Restore the behaviour and verify that the test passes.

Apply this rule to non-causal tests, tests that passed initially and facts implemented together without individual causal failures. Include tests that passed without a separate code change. Retain the required mutants for guards, pins and structural checks.

**Refactoring**

After all slice tests pass, apply the `ponytail` skill to the slice diff. Complete this work before Steps 5.6 and 5.7.

Preserve behaviour. Run the slice tests again. If the code changed, commit the refactoring separately in Phase 2. Otherwise, record the result in the plan. Do not create an empty commit.

**Check.** Each original and derived scenario has a passing test. All slice tests still pass. The refactoring commit or the recorded no-change result exists.

#### Rules for all three stages of Step 5.5

- **Derived scenarios.** For a new edge case, invariant or regression risk within scope, add the scenario to the spec. Mark it as derived. Write its test, demonstrate failure, then make it pass. Commit the scenario and test with that step.
- **Scope.** If a discovery changes expected behaviour or scope, stop the affected work for a user decision. Never change scope through a test.
- **Specification gaps.** If a required impact map missed an affected point, record the gap and its cost. Classify the gap as incomplete coverage, an impossible scenario or a hidden effect. If a delivery package was required, identify the failed item.
- **Design.** Implement behaviour behind the approved seams. For an [architecture change](SPEC-LAYOUT.md#architecture-changes), return to Step 3.1. Apply the adopted style. For DDD, follow [What adoption means in Step 5](ARCHITECTURE-GUIDELINE.md#what-adoption-means-in-step-5).
- **Vocabulary.** Resolve unclear domain terms with the user. Record them in `CONTEXT.md` before implementing the affected behaviour.
- **Sources.** Check lockfiles and installed versions. Use official framework documentation for those versions. Identify any facts you could not verify. Follow existing user interface components and screens.
- **Permissions.** If the execution system requires a grant, request one per batch of facts. Include edits, focused tests, proofs, restoration, the final passing run and the report.

#### Example — Issue an invoice

The new seam is `IssueInvoice`. Limit changes to the invoicing module, its tests and mandatory records.

| Scenario | Expected result |
|---|---|
| S1 | Issue an invoice with valid lines. |
| S2 | Reject an invoice without lines with `NoLines`. |
| S3 | Do not write an audit record for a rejected invoice. |

The plan assigns S2 to task T1. Task T2 covers issuing, persistence and auditing for S1 and S3.

```text
Phase 2   Commit 1   Declare IssueInvoice. Report NotImplemented without side effects.
                     Include the plan and register updates.
          Commit 2   Run S1, S2 and S3. Commit the tests and RED log.
                     S1 and S2 fail because the behaviour is missing.
                     S3 already passes because no operation writes an audit record.
          Commit 3   T1 rejects empty invoices. S2 and S3 pass. S1 fails.
          Task T2    Issue, save and record valid invoices. All tests pass.
                     Before committing, omit the early return for rejected invoices.
                     Confirm S3 fails. Restore the return. Confirm all tests pass.
          Commit 4   Commit the restored T2 implementation.
          Commit 5   Verify that all tests pass after refactoring. Commit the refactoring.
Trailers             Slice: invoicing-03
                     Phase: 2
Next                 Step 5.6, Step 5.7 and Phase 3 in the normal sequence.
```

### Scope changes

Check the effect of each proposed change before you check its path.

- Refer product, scope and compliance decisions to the user. Apply [Step 5.4](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios) when the approved scope, behaviour, success conditions or approved scenarios change.
- If a dependency emerges between slices in execution, pause the later slice. Reassess [admission](CONCURRENCY.md#admission). Continue independent work.
- Within the approved scope, proceed on planned paths and direct files in declared [areas](REGISTER-OPTIONS.md#areas). An area excludes subdirectories. Record and report new paths.
- Outside the envelope, apply a [pre-authorised class](#mechanical-amendment-classes) only if it covers the entire edit.
- Otherwise, the Slice Lead reviews the new area before any edit. If it introduces behaviour, a contract, a scenario or a compliance requirement, amend the spec through Step 5.4. In other cases, record and report the change.

### Mechanical amendment classes

These classes permit specific changes outside the envelope without repeating Step 5.4.

**M1 — Consumer propagation**

Use M1 only when an approved signature or constructor change causes a test, fake or stub to fail. Keep assertions unchanged. The only permitted edits are:

- Pass the new argument or dependency from a fixed fixture or the existing real source.
- Add the required import.
- Add the parameter to the fake. Forward or ignore it as applicable.

**M2 — Pinned value**

Update only the pinned hash, regular expression, text or count for an approved change. Derive the value from the approved bytes. Keep all other bytes identical. Verify that the guard still detects the same regression. Follow [Test integrity](STANDING-RULES.md#test-integrity).

**M3 — Migration renumbering**

Only the integrator can apply M3. Use it when file names determine migration versions and no shared database has applied the migration.

Treat the number as provisional until integration. Assign the next free version. Change only the file name and references to that number.

**Additional classes**

Apply only classes listed in the delivery package or in a project decision it cites. Respect the stated limits on callers, paths, symbols, fixtures and proofs.

**Conditions for every class**

1. If the entire edit to a path fits the class, the authorised role can proceed without waiting for the Slice Lead. Otherwise, obtain the Slice Lead's review first. In doubt, use Step 5.4.
2. Obtain written confirmation from a reviewer who did not write the changes. Self-review does not replace this confirmation.
3. Record the class, paths, changes and confirmation in a dated note in the spec and register. The project's envelope record may hold the note in place of the register.
4. Report the change.

Except for the file name and number references permitted by M3, classes M1–M3 never authorise:

- Production code or migration changes.
- Changes to the meaning of a spec or register entry.
- New tests or removed, skipped or weakened assertions.
- Changes to another slice's behaviour.

### 5.6 Verify

Before either Step 5.6 or Step 5.7, follow the [integration queue](CONCURRENCY.md#integration-queue) to select the sequence and prepare the work branch.

| Procedure | Order |
|---|---|
| Normal | Verify, review, complete Phase 3, then integrate. |
| Merge queue | Review first. Verify the combined tree under the queue lease. Integrate, then complete Phase 3. |

Run the [whole gate](STANDING-RULES.md#verification-requirements) at Step 5.6 in the selected sequence. In the merge queue, verify the exact combined commit under the lease.

Only after all applicable checks pass, set `verification.state` to `passed`. Record commands in `evidence.tests`. Include `evidence.browser` when a browser check ran.

Include the evidence in Phase 3. Do not create a separate Step 5.6 commit.

### 5.7 Review before done

Check [reviewer eligibility](ROLES.md#roles) before review. Apply the [independence requirements](STANDING-RULES.md#independent-review).

Apply the [review requirements](ROLES.md#review-requirements).

An independent implementation reviewer must neither write nor direct the changes. Self-review does not replace required independent integration reviews.

Review the changes against the approved spec and the [Four Agent Operating Principles](PRINCIPLES.md#four-agent-operating-principles). Use the row's `base` for `git diff <base>`. Include committed and uncommitted changes. Check new untracked files separately because this command omits them.

For an investigation, review the [result and evidence](SLICE-DISCIPLINE.md#verify-and-close) in place of item 2. Check the other items where applicable.

1. Every changed line serves the approved scope or a mandatory document. Exclusions hold. No refactoring exceeds the approved scope.
2. Each original, derived and governing-context scenario has a passing test. Each slice test maps to a scenario. Confirm approval for any change to scope or expected behaviour.
3. No test or guard was weakened. Each amendment satisfies its authorisation and class conditions.
4. The implementation follows the adopted architecture style. Apply the [DDD checks](ARCHITECTURE-GUIDELINE.md#what-adoption-means-in-step-5) when applicable.
5. [Slice discipline](SLICE-DISCIPLINE.md) holds. The slice reuses existing implementations through their original interfaces. Each placeholder is registered. Verify the authorisation and test-data restrictions for security placeholders.
6. Each contract suite passes against every implementation. Each replaced placeholder has been deleted.
7. Each new reversible migration ran in both directions on a disposable database. For an irreversible migration, document the alternative and rehearse it where possible.

If the project requests task reviews, review each task's failing tests and then its passing tests with the implementation. These reviews during Step 5.5 do not replace Step 5.7.

Correct findings. If a correction affects code, tests, migrations or build inputs, verify the changed tree with the whole gate. In a merge queue, complete corrections before the queued gate.

When all review checks pass, record [review evidence](ROLES.md#review-evidence) in `evidence.reviews`. Record the reviewer and date. For an agent reviewer, also record the model name.

#### Phase 3 and integration

- **Normal sequence.** Commit the review corrections, final spec, verification and review evidence, and register updates on the slice branch. Record provisional `done` and recompute readiness. Follow the integration procedure.
- **Merge queue.** After successful integration, complete Phase 3 on the integration branch with documentation and evidence only. Run the applicable document validators. Do not mark the authoritative row `done` before Phase 3 is complete.
- **Project profile `lite` only.** For implementation slices, combine Phase 3 with the last green step only if refactoring changed nothing and Phase 3 precedes integration. Complete verification and review on the uncommitted final tree. Follow the [combined commit rules](SPEC-LAYOUT.md#combine-phase-3-with-the-last-green-step). This combination is unavailable in a merge queue.

For `done`, set both readiness values to `false`, give each a reason and set `nextAction` to `"None"`. Recompute dependent readiness after the authoritative update. Release dependents only after the [completion requirements](STANDING-RULES.md#integration-and-completion) hold.

## Step 6 — Close the feature

Before closure, confirm that every slice and investigation of this feature is authoritatively `done` or `won't-do`. Each branch must be integrated or have a recorded decision on its disposition.

The integrator performs closure separately from integrations. Other features can remain in progress.

1. **Placeholders.** Run the [active placeholder query](STATUS-REGISTER.md#reading-the-register) for this feature. Each introduced placeholder needs a completed replacement or a recorded retention decision. An active placeholder blocks closure. Apply [Z4 and Z5](ZAFIR-PROFILE.md#rules-z1z7). A deployable build with a security placeholder requires explicit recorded user approval and test data only.
2. **Verification.** Apply the [feature closure checks](STANDING-RULES.md#verification-at-feature-closure). Run the whole gate, including the contract suites for all remaining implementations, unless the evidence meets every reuse condition.
3. **Specifications.** Add an implemented status line at the top of `brainstorm.md` and of `design.md` if it exists. Preserve their contents. Generate or update [HTML presentations](SPEC-LAYOUT.md#html-presentations) only on explicit request. Preserve earlier versions.
4. **Knowledge.** Record durable outcomes in the project wiki when available. Otherwise, use the designated decision document. Check that `CONTEXT.md` matches the code.
5. **Register.** Record `verification.state` as `passed` and `implementation.state` as `done`. Apply the [terminal state rules](STATUS-REGISTER.md#terminal-states). Record [closure evidence](STATUS-REGISTER.md#step-6--feature-closure). For abandoned work, preserve the decision or successor. Never invent a revision. Check [I8 and I9](REGISTER-SCHEMA.md#invariants).
6. **Metrics.** Use the [integration records](CONCURRENCY.md#metrics-per-integration) or Git history. Summarise the results in the `feature closed` note. Do not create another register.

Include these metrics:

- Time from admission to integration for each integrated slice.
- Amendments and specification gaps by type.
- Stops.
- Integration conflicts and queue time.
- Proportion of commits that changed only documentation.

Review the metrics and the concurrency limit periodically with the user.

Immediately before committing, check the integration branch revision and the staged files. If the result changed, reassess the verification evidence and update the register. Run the applicable document validators on the final changes.

After all six checks pass, create one closing commit. Include the status lines, register, applicable wiki and vocabulary updates, and any requested presentation changes.
