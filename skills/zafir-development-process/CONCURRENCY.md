# Concurrency and integration

Follow [SKILL.md](SKILL.md) and use the definitions in [Terms](TERMS.md#terms).

Read this procedure before concurrent execution and before every integration. Use the integration queue for slices, bug fixes, trivial changes and refactors. Each change has its own [work branch](STANDING-RULES.md#branch-management).

This procedure replaces the former *Parallel exception*. Two slices may change the same file if the admission rules and project restrictions permit it.

## Prerequisites

Execute slices sequentially by default.

The user can authorise concurrent execution for the project or a specific slice. Record the decision once in the `Decisions` section of `architecture.md`, the project's decision records or a dated register note.

Do not ask again when a recorded decision covers the slice. Permission does not require concurrent execution.

Before concurrent execution, confirm all four conditions:

1. The [whole gate](STANDING-RULES.md#verification-requirements) runs reliably on the combined tree.
2. An [independent reviewer](ROLES.md#roles) is available.
3. The project has one designated integrator.
4. The project has one authoritative integration branch.

If any condition is missing, run one slice at a time. Every slice in concurrent execution requires independent implementation review, including Lite slices.

Keep stricter project restrictions, such as a requirement for separate files. Apply them together with this procedure. Follow [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions).

## Cap

The default execution limit is three capacity units.

| Lane | Units per slice |
|---|---:|
| Lite | 1 |
| Local | 1 |
| Transversal | 2 |

Count the candidate and all slices in execution. Do not exceed the configured limit.

For example, one Transversal slice and one Local slice use all three default units. Two Transversal slices require at least four units and must satisfy the [admission rules](#admission).

The project may specify another limit. Reduce concurrent work when hosts, disk space or gate time restrict capacity. Review the limit with the [Step 6 metrics](IMPLEMENTATION.md#step-6--close-the-feature).

## Admission

The integrator makes one admission decision at a time.

For sequential execution, select the next unfinished slice of the feature. For concurrent execution, prefer the agreed table order among eligible slices. Priority alone does not create a dependency. Apply [Z1](ZAFIR-PROFILE.md#z1--priority-and-dependencies).

Before admitting a slice, verify all applicable conditions:

- The user approved the current spec in Step 5.4.
- The authoritative register shows `implementable.value` as `true`.
- Every actual dependency is `done` in the authoritative register. A worker's provisional result does not satisfy this condition.
- The [freshness check](PREPARATION.md#just-in-time-and-freshness) passed.
- The configured limit and available resources permit admission.
- For concurrent execution, confirm the prerequisites, user authorisation and `parallelAllowed: true` under [Z6](#register-fields). Apply the declared mappings for compatibility profiles.

Compare the candidate with each slice in execution. Apply these restrictions:

| Condition | Action |
|---|---|
| One slice needs another's behaviour, contract, decision or investigation result, directly or indirectly. | Wait for the dependency to be authoritatively `done`. |
| Both slices are Transversal. | Run them sequentially unless capacity suffices, their domains are separate and they share no function. |
| Both slices would change the same function, rule, guard or migration. | Run them sequentially. If the overlap is only apparent, use the impact maps to establish which elements each slice changes. |

Overlapping file paths alone do not block admission. Separate paths alone do not establish independence.

If a dependency emerges during execution, pause the later slice. Reassess its admission. Continue independent work.

Use a separate branch and worktree for each slice. Isolate mutable test resources, including databases, ports, caches, fixtures and run directories.

Track workers, worktrees and admission events in the execution system. Do not add register states or create commits for these events.

## Integration queue

The integrator handles one integration at a time. Process candidates in order of readiness. A later candidate may pass an earlier one only because of a declared dependency.

Use the applicable route below. For a short path, use its required review and commits. Slice phase requirements apply to slices.

### Individual integration

1. **Freeze the candidate.** Identify the reviewed commit. For a slice, confirm that [Step 5.7](IMPLEMENTATION.md#57-review-before-done) covered the changes from `base`.
2. **Update the work branch.** Merge the current integration branch into it. Preserve original commits, their identifiers and `base`. Do not rebase, squash or cherry-pick. Reconcile [shared records](#registers-and-shared-records).
3. **Record conflict resolutions.** In the merge commit message, identify each file, the changes retained and the reason.
4. **Verify the combined tree.** Run focused tests for conflicts and areas changed by the update. Run the whole gate unless the applicable route permits reuse of evidence.
5. **Review the update.** Compare the merged result with the reviewed candidate. A reviewer who neither made nor directed the integration changes checks the differences. This review supplements the original review.
6. **Resolve conflicts within the approved scope.** Stop if a resolution changes approved behaviour or affects another slice's rule, compliance proof or guard. Refer technical decisions within scope to the Slice Lead. Refer product, scope and compliance decisions to the user. Obtain the required decision before continuing. Verify and review any resulting changes.
7. **Integrate.** Confirm that the integration branch still points to the revision used in step 2. If it moved, repeat from step 2. Otherwise, use `git merge --no-ff`. Include the reconciled register and integration evidence.

For each slice integration, include the trailers `Slice: <id>` and `Phase: integration`. Preserve the original failing-test commits in Git history. Publish only the verified result.

If integration fails, leave the integration branch unchanged. Preserve the work branch and report the blocker.

### Sequential shortcut

Use this shortcut only if no other work is in execution and the integration branch has not moved since the work branch started.

Skip steps 2–5. Use the passing whole gate on the frozen candidate as combined-tree evidence. Confirm the integration branch is still unchanged before `git merge --no-ff`. If it moved, use the normal update procedure.

### Merge queue

When one exclusive lease serialises whole gates, use the merge queue by default for concurrent slices. The lease allows only one candidate to run the gate and integrate at a time.

1. Complete the slice tasks and Step 5.7. Request the gate. Do not run a separate integration gate.
2. When the lease is available, merge the current integration branch into the slice branch. Follow individual integration steps 2–3. For a code conflict, release the lease and return the slice to its team. Always reconcile shared records by ID.
3. For a clean merge, run Step 5.6 on that exact commit under the lease. In parallel, an independent reviewer checks the update, including files changed on both sides.
4. Integrate immediately after the gate and review pass and all required decisions are resolved. Apply individual integration steps 6–7. If verification or review fails, do not integrate. Release the lease and return the findings.
5. After integration, complete Phase 3 on the integration branch. Include only documentation and evidence. Run the applicable document validators. If Phase 3 is incomplete, keep dependent work on hold.

Do not combine Phase 3 with the last green step in this route.

### Routing a ready slice outside the merge queue

Merge the current integration branch into the slice branch before its own whole gate. After Phase 3, use `git merge-tree --write-tree` to compute the proposed merge without a worktree.

Compare the result with the tree covered by the last passing whole gate. Apply [verification evidence rules](STANDING-RULES.md#reuse-of-verification-evidence).

| Result | Action | Verification |
|---|---|---|
| Identical trees | Integrate individually. | Cite the passing whole gate. |
| Only eligible documentation differs | Integrate individually. | Run the applicable document validators. |
| Code differs and the merge is clean | Join the next [batch](#batches) with the other ready candidates. | Run one whole gate for the batch. |
| The merge has conflicts | Return to the slice branch. Apply individual integration steps 2–5. | Run the slice's whole gate again and reassess the route. |

Classify changes by their effect. Tests, migrations, scripts, build files and fixtures count as code. Treat generated files that affect execution, testing or compilation as code, even in the documentation directory.

Reusing gate evidence does not waive the applicable review or the final branch check.

### Batches

Use a batch to integrate several ready changes together. Eligible candidates include slices with Phase 3 complete, bug fixes and refactors.

1. Create a batch branch from the current integration branch. Freeze and review each candidate. Do not update the candidates separately.
2. Merge each candidate into the batch branch with `git merge --no-ff`. Include the applicable trailers. Reconcile register rows and shared records by ID after each merge.
3. Record each conflict resolution in the corresponding merge commit.
4. Before the gate, obtain an independent review of the resolutions. The reviewer checks each conflict resolution and manual edit against the merged inputs. Provide the list of files changed by multiple candidates. Check for conflicting behaviour even when Git reports no conflict.
5. Apply the stop conditions and decision rules in individual integration step 6.
6. Run focused tests for the conflicting areas. Run one whole gate on the combined tree.
7. Prepare a documentation-only closure commit with register states, notes, evidence and metrics. Include one `Slice:` trailer per slice and `Phase: integration`. Run the applicable document validators. If the integration branch moved, merge it into the batch branch and repeat from step 4 for the changes. Otherwise, publish the verified batch and its closure together by fast-forward or `git merge --no-ff`, according to project policy.
8. If the batch fails, leave the integration branch unchanged. Identify the failing candidate. Return it to its branch with the finding. Create a new batch branch without that candidate and repeat. If you cannot isolate the cause, integrate candidates individually.

**Metrics per integration**

Record these metrics for each candidate in the integration commit or the batch closure commit:

- Time from admission to integration.
- Conflicts and time spent resolving them.
- Number of whole-gate runs.
- Amendments and specification gaps.

You may review the metrics at any integration. Aggregate them from Git at Step 6.

### Completion and dependent work

After individual integration or batch publication, check [Z3](ZAFIR-PROFILE.md#z3--completion-requirements) for each slice. In a merge queue, wait for Phase 3.

Verify integration, all required checks, reviews and phase commits. Confirm that the authoritative register contains the required evidence. Accept only the [permitted commit combinations](SPEC-LAYOUT.md#lite-project-exceptions).

Recompute readiness and release eligible dependents as soon as the authoritative register confirms completion. Do not wait for unrelated work.

## Registers and shared records

Only the integrator updates the authoritative register. Coordinate these updates with integrations, including separate [Phase 1 commits](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios), plan revisions and feature closure.

Follow the [safe update procedure](STATUS-REGISTER.md#safe-update-procedure-for-a-skill) even when Git reports no conflict.

1. Start with the authoritative register. Use a script to apply the candidate's changes by `id`. Never replace the entire register with a worker's copy.
2. Prepare complete rows. Preserve unrelated fields, row order and authoritative scheduling fields, including `dependsOn`, `parallelAllowed`, `plannedFiles` and any declared `areas`.
3. Add new notes separately. Preserve previous notes and avoid duplicates.
4. Recompute readiness for changed items and their direct and indirect dependents. Validate the result before publication.

Merge other ID-based records, including matrices, assessments and indexes, by ID. Regenerate generated files on the combined tree. Never merge them manually.

For [Z8](REGISTER-OPTIONS.md#partitioned-storage-z8), update the source files. Generate and validate the aggregate register.

Pause only slices whose planning documents change during a plan revision. For [feature closure](IMPLEMENTATION.md#step-6--close-the-feature), check that feature's own slices, investigations and branches. Other features may remain in progress.

## Register fields

Apply [Z6](ZAFIR-PROFILE.md#z6--concurrent-execution) to slices and investigations.

1. Set `parallelAllowed` to `false` by default. If paths are unknown, use `plannedFiles: []` and keep permission false.
2. When paths are known, record unique, normalised repository-relative file paths without glob patterns.
3. Set `parallelAllowed` to `true` only when the list is non-empty and the recorded user authorisation covers the work item. Cite the applicable project decision in the Step 4 note.

The envelope combines `plannedFiles` and optional [areas](REGISTER-OPTIONS.md#areas). Use repository-relative directory paths ending in `/` without glob patterns. An area covers only direct files in the specified directory. It does not replace `plannedFiles` or extend the approved scope.

Within a declared area, proceed with approved work. The integrator records and reports each new path. For a new area, follow [Scope changes](IMPLEMENTATION.md#scope-changes).
