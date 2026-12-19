# Short paths

At [Step 0](SKILL.md#step-0--apply-this-skill), apply [Request classification](CLASSIFICATION.md#request-classification) in order. Use [Terms](TERMS.md#terms) for process vocabulary.

A short path replaces only the steps it names. The [standing rules](STANDING-RULES.md#standing-rules) still apply. The `lite` profile determines how to prepare and implement slices. It does not determine the request type.

Before each decision, check the [governing context](GOVERNING-CONTEXT.md). If the request type remains unclear, follow [Classification uncertainty](CLASSIFICATION.md#classification-uncertainty).

Use a separate work branch for each change. Write tests before implementing new or changed behaviour. Review every change.

| Work | Implementation review |
|---|---|
| Refactor or any concurrent execution | Independent review required |
| Sequential bug fix, trivial change or Lite slice | Self-review permitted |

Follow [Independent review](STANDING-RULES.md#independent-review). Self-review does not replace required amendment confirmations or independent integration reviews.

Use the [integration queue](CONCURRENCY.md#integration-queue) for every integration. Use the [sequential shortcut](CONCURRENCY.md#sequential-shortcut) only when no other work is in execution and the integration branch has not moved since the work branch started.

## Trivial change

Use this path only if all conditions hold:

- The change introduces or changes no domain term.
- It declares no contract and introduces or refines no placeholder.
- It leaves `architecture.md` unchanged and adds no security rule.
- The request alone provides enough information to write the tests.
- The change affects at most three source files. Exclude test files from this count.

Skip the brainstorm, slice specification and refinement interview. Start at action 2 of the [bug fix workflow](#bug-fix-workflow).

If a decision becomes necessary during the change, stop the affected work and return to [Step 1](PLANNING.md#step-1--governing-context-check).

<a id="behaviour-free-refactor-r-lane"></a>

## Behaviour-free refactor

Use the Refactor path only for changes that preserve behaviour. A standalone refactor or mechanical change can affect any number of files. Apply both conditions:

1. Preserve domain terms, scenarios, approved seams, security rules, external contracts and compliance records. External contracts include APIs, schemas, migrations, file formats and events.
2. Tests must pass before and after the change. Preserve assertions. Apply only the edits permitted by [M1 and M2](IMPLEMENTATION.md#mechanical-amendment-classes) when adapting tests. M1 preserves assertions. M2 changes only the approved pinned value.

If a decision affects behaviour, a contract or compliance, stop this procedure and enter the full workflow. If eligibility remains uncertain, ask the user to classify the request before continuing.

### Procedure

1. Write a technical note in the project's decision records. Include the goal, invariant to preserve, affected areas and verification method.
2. Obtain user approval for the note in the conversation. Do not use an HTML presentation for this approval.
3. Run the whole gate on the starting revision of the work branch. All checks must pass before you change the code.
4. Make one logical change at a time. Run the whole gate before each commit. Commit only after all checks pass. Include the note with the first change.
5. Confirm that the whole gate passed on the final result. Obtain an independent review against both eligibility conditions.
6. Add a register note naming the affected feature. The integrator merges the change through the integration queue.

One agent can implement the refactor. The [independent reviewer](ROLES.md#independent-review) must neither perform nor direct that work.

For refactoring within a slice, follow [Stage 3 of Step 5.5](IMPLEMENTATION.md#stage-3--turn-the-tests-green-one-at-a-time).

## Lite project

Apply this procedure when the user selects the `lite` profile. Follow [Planning](PLANNING.md) and [Preparation](PREPARATION.md) with the following provisions.

| Step | Procedure |
|---|---|
| 1 | Check the governing context as usual. |
| 2 | Use one `brainstorm.md` in the project slug directory by default. Obtain approval for the initial document. Add later create, read, update or delete requirements as sections. Obtain approval for each addition by path and version before planning its slices. |
| 3.1 | Maintain `architecture.md`. Record `Profile: lite`, the architecture style, stack and constraints. Use `Architecture style: none` if the user selects no style. A module map is optional. |
| 3.2 | Defer the feature design by default without asking. Record the deferral in `brainstorm.md` and the feature row. Record the decision date. |
| 4 | Plan slices and tiers as usual. Use the Lite lane for every slice, including the first in a dependency chain. |
| 5 | Apply the preparation and implementation rules below. |
| 6 | Follow the standard [feature closure procedure](IMPLEMENTATION.md#step-6--close-the-feature). |

If the user requests a [separate feature](SPEC-LAYOUT.md#lite-projects), create its own directory and `brainstorm.md`. Start a separate slice numbering sequence. Keep the project profile.

For an existing project, preserve approved choices. Follow [Existing projects](SPEC-LAYOUT.md#existing-projects) if the profile, style or architecture document is missing.

### Preparation and implementation

1. Use one preparation decision round only if a decision is needed. With no open decisions, proceed directly to Step 5.4.
2. Identify the seams and acceptance scenarios. Write one line of feasibility design per scenario. Omit the impact map, delivery package and pre-mortem.
3. Register placeholders. Resolve `governingContext` before approval.
4. Obtain [approval of the Markdown specification](SPEC-LAYOUT.md#slice-approval) by path and version. Generate HTML only on request. Exclude it from approval and the Phase 1 commit. The renderer adoption rules still apply.
5. At admission, compare changes since approval with the envelope, acceptance scenarios and approved seams. Apply the [freshness check](PREPARATION.md#just-in-time-and-freshness) and all other admission requirements.
6. Follow all three stages of [Step 5.5](IMPLEMENTATION.md#55-plan-write-the-slices-tests-then-implement-one-test-at-a-time). Plan the work, write the complete test battery and RED log, then make the tests pass incrementally. Complete the refactoring check before verification and review.

### Optional commit combinations

Apply the [Lite commit rules](SPEC-LAYOUT.md#lite-project-exceptions). Each combination preserves the required approvals, contents, checks and evidence.

**Phase 1 with the first Phase 2 commit**

Combine these commits only if the authoritative register already permits implementation and all admission requirements hold. Otherwise, create a separate Phase 1 commit.

Use the first applicable Phase 2 commit on the slice branch. This can be the skeleton, test plumbing or tests commit. Include the Phase 1 contents and use the trailer `Phase: 2`.

Use the starting revision of the slice branch as `base`. This revision is the parent of the combined commit. Use it for the freshness check and `git diff <base>`.

**Phase 3 with the last green step**

Combine these commits only if refactoring produces no changes and Phase 3 precedes integration. Never use this combination in a merge queue.

Run Step 5.6 and Step 5.7 on the uncommitted final tree. Repeat the applicable checks after corrections. Include the last green change, review corrections, final spec, evidence and register updates. Use the trailer `Phase: 3`.

## Bug fix workflow

For a bug fix, skip the slice workflow and start at action 1. For a trivial change, start at action 2.

1. **Diagnose.** Before forming a hypothesis, reproduce the exact failure with a test, script or request on the work branch. Reduce the reproduction to the smallest failing case. Rank the hypotheses and change one variable at a time to identify the cause. If the request requires new functionality, return to [Step 1](PLANNING.md#step-1--governing-context-check).
2. **Test.** For a bug fix, adapt an existing test or write a test at the seam where the defect occurs. For a trivial change, write a test for the requested behaviour. Confirm that the test fails for the expected reason. Commit the failing test alone. Name the defect or requested behaviour in the commit message.
3. **Implement.** Change only the code necessary to correct the defect or deliver the requested behaviour.
4. **Verify and review.** Run the whole gate. Review the changes against [Surgical Changes](PRINCIPLES.md#p3-surgical-changes). Resolve findings and repeat the required checks.
5. **Confirm and commit.** Check the result against the governing context. Commit the verified change and any resulting `CONTEXT.md` or wiki updates. For a trivial change, include a register note naming the affected feature. If no feature applies, use the commit message as the record.
6. **Integrate.** The integrator merges the work branch through the integration queue. Use `git merge --no-ff` for an individual change or its merge into a batch.

Confirm that the failing-test commit, verified-change commit and merge commit exist. Verify that passing gate evidence covers the result on the integration branch.
