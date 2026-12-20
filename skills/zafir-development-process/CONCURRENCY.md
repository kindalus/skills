# Concurrency and integration

Follow [SKILL.md](SKILL.md) and use the definitions in [Terms](TERMS.md#terms).

Read the prerequisites, capacity and admission rules before concurrent execution. For every integration, start at the [integration queue](#integration-queue). Read the selected route and the common checks it references. Each change has its own [work branch](STANDING-RULES.md#branch-management).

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

For a short path, use its required review and commits. For slices and investigations, apply the phase requirements. Apply the [metrics rules](#metrics-per-integration) to each candidate.

For each slice integration, include the trailers `Slice: <id>` and `Phase: integration`. Preserve the original failing-test commits in Git history. Publish only the verified result.

If integration fails, leave the integration branch unchanged. Preserve the work branch and report the blocker.

For a slice or investigation, select the sequence after Step 5.5, before starting either Step 5.6 or Step 5.7.

1. If the [merge queue](#merge-queue) applies, follow that sequence through Phase 3. Start with Step 5.7.
2. Otherwise, use the normal sequence. Before Step 5.6, check the [sequential shortcut](#sequential-shortcut) conditions. If they fail, [prepare the slice branch](#routing-a-ready-slice-outside-the-merge-queue) before verification. Then complete Steps 5.6 and 5.7 and Phase 3.
3. After Phase 3 in the normal sequence, keep any assigned [batch](#batches). If you selected the shortcut, recheck its conditions. If either fails, go directly to [individual integration](#individual-integration). If both hold, complete the shortcut. For a candidate prepared outside the shortcut, [compare the proposed merge](#routing-a-ready-slice-outside-the-merge-queue).

For a short path, complete its own verification, review and commits. Keep an assigned batch. Otherwise, use the [sequential shortcut](#sequential-shortcut) if eligible or [individual integration](#individual-integration) if ineligible.

### Sequential shortcut

Use this route only if no other work is in execution and the integration branch has not moved since the work branch started.

1. **Identify the revisions.** Identify the starting revision of the work branch and the reviewed commit. Confirm the required review. For a slice or investigation, check that [Step 5.7](IMPLEMENTATION.md#57-review-before-done) covered the changes from `base`.
2. **Prepare the result.** Reconcile [shared records](#registers-and-shared-records) by ID, even when Git reports no conflict. Regenerate applicable files and validate the resulting register.
3. **Check the evidence.** Compare the proposed result with the tree covered by the last passing whole gate. Include review corrections, Phase 3 changes and reconciled records. Apply the table below. Obtain any required [independent review](ROLES.md#review-requirements) of integration changes.
4. **Check again immediately before merging.** If the candidate changed, repeat the affected checks and reviews, then repeat this step. If other work started or the integration branch moved, leave the shortcut. Go directly to [individual integration](#individual-integration). Do not restart route selection or wait for a batch.
5. **Integrate.** Use `git merge --no-ff` unless the exception below applies. Preserve the original commits. Include the reconciled register and integration evidence.

   For a [simplified standalone refactor](SHORT-PATHS.md#simplified-standalone-refactor), the integrator may use `git merge --ff-only <verified-commit>` if all conditions hold:

   - Project rules permit fast-forward integration. No rule or automation requires a merge commit.
   - The verified commit has one parent. That parent is the current tip of the integration branch.
   - The commit contains the complete result. All required records and evidence are available without another commit.

   If the fast-forward fails, leave the integration branch unchanged. Resolve the cause. Repeat step 4 and use `git merge --no-ff` if the shortcut still applies.
6. **Confirm completion.** For a short path, confirm the required commits and evidence. For a slice or investigation, check [completion and dependent work](#completion-and-dependent-work) before releasing dependents.

Apply the [evidence rules](STANDING-RULES.md#reuse-of-verification-evidence) to the actual effects of each change.

| Difference from the verified tree | Action |
|---|---|
| None | Reuse the passing whole gate evidence. |
| Only eligible documentation differs | Reuse the evidence and run the applicable document validators. |
| Code, tests, fixtures, scripts, migrations or build inputs differ | Run the whole gate on the proposed result. Include generated files that affect execution, testing or compilation, wherever they are stored. |
| Coverage is uncertain | Check the differences. If you cannot establish coverage, run the whole gate on the proposed result. |

### Individual integration

1. **Freeze the candidate.** Identify the reviewed commit. For a slice, confirm that [Step 5.7](IMPLEMENTATION.md#57-review-before-done) covered the changes from `base`.
2. **Update the work branch.** Identify the current integration tip. If the work branch already contains that commit, skip the update merge. Otherwise, merge that commit into the work branch. Preserve original commits, their identifiers and `base`. Do not rebase, squash or cherry-pick. In both cases, reconcile [shared records](#registers-and-shared-records). Apply the stop conditions in step 6 before resolving any conflict.
3. **Record conflict resolutions.** In the merge commit message, identify each file, the changes retained and the reason.
4. **Verify the combined tree.** Run focused tests for conflicts and areas changed by the update. For individual integration outside the merge queue, apply the [evidence rules](STANDING-RULES.md#reuse-of-verification-evidence) to the final combined tree, including reconciled records. Run the whole gate after a conflict or when reuse is not permitted.
5. **Review the update.** Compare the result with the reviewed candidate. An independent [integration reviewer](ROLES.md#review-requirements) checks new differences and conflict resolutions, including effects on consumers and dependencies. If there are no differences, no resolutions and no new interactions, cite the existing review unless the project requires a fresh review. If uncertain, obtain independent review. This rule does not replace Step 5.7 or the reviews required for the merge queue and batches.
6. **Resolve conflicts within the approved scope.** Stop if a resolution changes approved behaviour or affects another slice's rule, compliance proof or guard. Refer technical decisions within scope to the Slice Lead. Refer product, scope and compliance decisions to the user. Obtain the required decision before continuing. Verify and review any resulting changes.
7. **Integrate.** Confirm that the candidate still matches the verified and reviewed result and that the integration tip still matches step 2. If the candidate changed, repeat from step 1. If only the integration tip changed, repeat from step 2. When both checks pass, use `git merge --no-ff`. Include the reconciled register and integration evidence.

### Merge queue

When one exclusive lease serialises whole gates, use the merge queue by default for concurrent slices. The lease allows only one candidate to run the gate and integrate at a time.

1. Complete the slice tasks and Step 5.7. Request the gate. Do not run a separate integration gate.
2. When the lease is available, merge the current integration branch into the slice branch. Follow individual integration steps 2–3. For a code conflict, release the lease and return the slice to its team. Always reconcile shared records by ID.
3. After reconciliation, ensure the candidate commit includes the complete result. Run Step 5.6 on that exact commit under the lease. In parallel, an independent reviewer checks the update, including files changed on both sides.
4. Apply the decision rules in individual integration step 6. If verification or review fails, release the lease and return the findings. Before publication, check both revisions:

   - If the candidate changed, release the lease. Return to step 1 of this queue and reassess the review.
   - If only the integration tip changed, repeat from step 2 of this queue under the lease. Repeat verification and independent integration review.
   - If both revisions still match, all checks passed and all decisions are resolved, integrate immediately with `git merge --no-ff`. Include the reconciled register and integration evidence. Release the lease.
5. After integration, complete Phase 3 on the integration branch. Include only documentation and evidence. Run the applicable document validators. If Phase 3 is incomplete, keep dependent work on hold.

Do not combine Phase 3 with the last green step in this route.

### Routing a ready slice outside the merge queue

Before Step 5.6, apply individual integration steps 2, 3 and 6. Obtain independent review of any integration changes.

After Phase 3, use `git merge-tree --write-tree` to compute the proposed merge without a worktree.

Compare the result with the tree covered by the last passing whole gate. Apply [verification evidence rules](STANDING-RULES.md#reuse-of-verification-evidence).

| Result | Action | Verification |
|---|---|---|
| Identical trees | Integrate individually. | Cite the passing whole gate. |
| Only eligible documentation differs | Integrate individually. | Run the applicable document validators. |
| Code differs, the merge is clean and other eligible candidates are ready for the same batch | Join the [batch](#batches). | Run one whole gate for the batch. |
| Code differs, the merge is clean and no such batch is available | Use [individual integration](#individual-integration) without waiting. | Run the whole gate on the combined tree. |
| The merge has conflicts | Return to the slice branch. Apply individual integration steps 2–6. | Use the whole gate from step 4 to reassess the route. |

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

### Metrics per integration

For a short path integrated through the [sequential shortcut](#sequential-shortcut) outside a feature, omit the four metrics below unless the project requires them. Keep all required verification, review and integration evidence.

When required, record these metrics for each candidate in the integration commit or the batch closure commit:

- Time from admission to integration.
- Conflicts and time spent resolving them.
- Number of whole-gate runs.
- Amendments and specification gaps.

For slices, cite existing Git records for any metric they establish unambiguously. Record only missing values. Keep queue time separate from total time since admission for [Step 6](IMPLEMENTATION.md#step-6--close-the-feature). Do not infer zero from missing evidence. Aggregate the metrics from Git at Step 6. If you total whole-gate runs, count each shared batch run once.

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
