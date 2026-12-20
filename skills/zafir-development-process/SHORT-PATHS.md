# Short paths

At [Step 0](SKILL.md#step-0--apply-this-skill), apply [Request classification](CLASSIFICATION.md#request-classification) in order. Use [Terms](TERMS.md#terms) for process vocabulary.

A short path replaces only the steps it names. The [standing rules](STANDING-RULES.md#standing-rules) still apply. Check the [impact and risk](CLASSIFICATION.md#trace-the-impact) before using a short path. The project profile does not select a request type or slice lane.

Before each decision, check the [governing context](GOVERNING-CONTEXT.md). If the request type remains unclear, follow [Classification uncertainty](CLASSIFICATION.md#classification-uncertainty).

Use a separate work branch for each change. Write tests before implementing new or changed behaviour. Review every change.

Apply the [review requirements](ROLES.md#review-requirements). Reassess eligibility and reviewer independence whenever new evidence changes the impact or risk.

Follow [Independent review](STANDING-RULES.md#independent-review). Self-review does not replace required amendment confirmations or independent integration reviews.

Use the [integration queue](CONCURRENCY.md#integration-queue) for every integration. Check whether the [sequential shortcut](CONCURRENCY.md#sequential-shortcut) applies.

## Trivial change

Assess the complete request, including the combined effects of all changes. Do not split the request to qualify for this path.

Use this path only if all conditions hold:

- The change introduces or changes no domain term.
- It declares no contract and introduces or refines no placeholder.
- It leaves `architecture.md` unchanged and adds no security rule.
- The request alone provides enough information to write the tests.
- No [Transversal criterion](CLASSIFICATION.md#transversal) applies. The evidence confirms all [Lite criteria](CLASSIFICATION.md#lite) for the complete change.

Skip the brainstorm, slice specification and refinement interview. Start at action 2 of the [bug fix workflow](#bug-fix-workflow).

If new evidence calls eligibility into question, stop the affected work and preserve the work already done. Apply the first matching rule below.

- If a product decision is needed, return to [Step 1](PLANNING.md#step-1--governing-context-check).
- If any condition fails, reclassify the request at [Step 0](SKILL.md#step-0--apply-this-skill).
- If eligibility remains uncertain, follow [Classification uncertainty](CLASSIFICATION.md#classification-uncertainty) before continuing.

<a id="behaviour-free-refactor-r-lane"></a>

## Behaviour-free refactor

Use the Refactor path only for changes that preserve behaviour. A standalone refactor or mechanical change can affect any number of files. Apply both conditions:

1. Preserve domain terms, scenarios, approved seams, security rules, external contracts and compliance records. External contracts include APIs, schemas, migrations, file formats and events.
2. Tests must pass before and after the change. Preserve assertions. Apply only the edits permitted by [M1 and M2](IMPLEMENTATION.md#mechanical-amendment-classes) when adapting tests. M1 preserves assertions. M2 changes only the approved pinned value.

If a decision affects behaviour, a contract or compliance, stop this procedure and enter the full workflow. If eligibility remains uncertain, ask the user to classify the request before continuing.

For refactoring within a slice, follow [Stage 3 of Step 5.5](IMPLEMENTATION.md#stage-3--turn-the-tests-green-one-at-a-time).

### Simplified standalone refactor

Use this option only when all conditions hold:

- Execution is sequential.
- The user explicitly requested the refactor and the scope is clear.
- No [Transversal criterion](CLASSIFICATION.md#transversal) applies. Evidence confirms all [Lite criteria](CLASSIFICATION.md#lite). Assess the consequences of a possible regression for consumers and dependencies.
- Existing tests cover the behaviour to preserve. Tests, test data and guards stay unchanged.

If any condition fails, use the standard procedure below. If you discover this during the work, pause the affected work. Recheck eligibility and obtain the required approvals before continuing. Arrange independent review. If behaviour or an external contract must change, leave the Refactor path.

### Procedure

Resolve open decisions before editing code. Respect project approval requirements in both cases.

1. Identify the goal, behaviour to preserve, affected areas and verification method.
   - **Simplified:** Include these details in the execution plan. The explicit request covers this scope. No separate technical note or second approval is required.
   - **Standard:** Write these details in a technical note in the project's decision records. Obtain user approval in the conversation. Do not use an HTML presentation for this approval.
2. Run the whole gate on the starting revision of the work branch. All checks must pass before you change the code.
3. Make one logical change at a time. Include the [refactor record](#refactor-record) with the first change. Run the whole gate before each commit. Commit only after all checks pass.
4. Confirm that the passing gate evidence covers the final result. Recheck the actual changes against the eligibility conditions. Apply the [review requirements](ROLES.md#review-requirements). Compare the result with the goal and the initial evidence. Preserve the required written confirmations for [M1 and M2](IMPLEMENTATION.md#mechanical-amendment-classes).
5. The integrator merges the change through the integration queue. For a simplified refactor, check the [fast-forward conditions](CONCURRENCY.md#sequential-shortcut).

### Refactor record

For a standalone refactor, use the register if it exists. Follow the [safe update procedure](STATUS-REGISTER.md#safe-update-procedure-for-a-skill).

- If specific work items are affected, list all their existing IDs in `items`. Follow the declared compatibility mapping. Never invent an ID.
- For project-wide work, add one [project-wide note](REGISTER-SCHEMA.md#work-item-references). Omit `items` when the schema permits it.

If the project has no register and no other rule requires one, use the first change's commit message. Do not create a register solely for this record.

For the simplified option, include the goal, behaviour to preserve, affected areas and verification method in the record. For the standard option, commit the approved technical note with the first change and reference it in the record. If these details change later, append a new note or use the corresponding commit message under the same rules. Preserve the original commits and [note history](REGISTER-SCHEMA.md#note-history).

## Lite project

Apply this procedure when the user selects the `lite` profile. Follow [Planning](PLANNING.md) and [Preparation](PREPARATION.md) with the following provisions.

| Step | Procedure |
|---|---|
| 1 | Check the governing context as usual. |
| 2 | Use one `brainstorm.md` in the project slug directory by default. Obtain approval for the initial document. Add later create, read, update or delete requirements as sections. Obtain approval for each addition by path and version before planning its slices. |
| 3.1 | Maintain `architecture.md`. Record `Profile: lite`, the architecture style, stack and constraints. Use `Architecture style: none` if the user selects no style. A module map is optional. |
| 3.2 | Defer the feature design without asking when the approved sources support planning and the user has not requested a design. Follow the [design deferral rules](SPEC-LAYOUT.md#design-deferral). Check whether [Step 3.1](PLANNING.md#default-deferral-in-the-architecture-commit) already recorded the deferral. |
| 4 | Plan slices and tiers as usual. Select the [lane](CLASSIFICATION.md#slice-classification) for each slice by impact and risk. |
| 5 | Apply the preparation and implementation rules below. |
| 6 | Follow the standard [feature closure procedure](IMPLEMENTATION.md#step-6--close-the-feature). |

If the user requests a [separate feature](SPEC-LAYOUT.md#lite-projects), create its own directory and `brainstorm.md`. Start a separate slice numbering sequence. Keep the project profile.

For an existing project, preserve approved choices. Follow [Existing projects](SPEC-LAYOUT.md#existing-projects) if the profile, style or architecture document is missing.

### Preparation and implementation

Follow [Preparation](PREPARATION.md) for context, approval and admission. Apply the [refinement checks](PREPARATION.md#52-refine-and-stress-test-the-slice) and all requirements for the selected lane.

- For an implementation slice, check the approved seams and scenarios for the Lite lane or the impact map for Local and Transversal. Complete the three stages of [Step 5.5](IMPLEMENTATION.md#55-plan-write-the-slices-tests-then-implement-one-test-at-a-time).
- For an investigation, check the approved criteria and method and any required impact map at admission. Use the [investigation procedure](SLICE-DISCIPLINE.md#investigations) at Step 5.5.

Apply the [freshness check](PREPARATION.md#just-in-time-and-freshness) and all other admission requirements.

### Optional commit combinations

Keep [Phase 1](SPEC-LAYOUT.md#phase-1--preparation) separate. Only the [final combination](SPEC-LAYOUT.md#combine-phase-3-with-the-last-green-step) is available for new work.

**Phase 3 with the last green step**

For implementation slices only, check the linked conditions before leaving the last green step uncommitted. Never use this combination in a merge queue.

## Bug fix workflow

For a bug fix, skip the slice workflow and start at action 1. For a trivial change, start at action 2.

1. **Diagnose.** Before forming a hypothesis, reproduce the exact failure with a test, script or request on the work branch. Reduce the reproduction to the smallest failing case. Rank the hypotheses and change one variable at a time to identify the cause. Reassess the [impact and risk](CLASSIFICATION.md#trace-the-impact) after diagnosis. If the request requires new functionality, return to [Step 1](PLANNING.md#step-1--governing-context-check).
2. **Test.** For a bug fix, reuse the test from action 1 if it checks the expected behaviour at the seam where the defect occurs. Otherwise, adapt an existing test or write one at that seam. For a trivial change, write a test for the requested behaviour. Confirm that the test fails for the expected reason. Commit the failing test alone. Name the defect or requested behaviour in the commit message.
3. **Implement.** Change only the code necessary to correct the defect or deliver the requested behaviour.
4. **Verify and review.** Run the whole gate. Confirm the [required review](ROLES.md#review-requirements) from the actual changes and their effects. Review the changes against [Surgical Changes](PRINCIPLES.md#p3-surgical-changes). Resolve findings and repeat the required checks.
5. **Confirm and commit.** Check the result against the governing context. Commit the verified change and any resulting `CONTEXT.md` or wiki updates.

   For a trivial change, use the first applicable rule:

   - If no feature applies, use the commit message as the record.
   - If a register exists or another rule requires one, include a register note naming the affected feature.
   - Otherwise, name the affected feature in the commit message. Do not create a register solely for this note.

6. **Integrate.** The integrator merges the work branch through the integration queue. Use `git merge --no-ff` for an individual change or its merge into a batch.

Confirm that the failing-test commit, verified-change commit and merge commit exist. Verify that passing gate evidence covers the result on the integration branch.
