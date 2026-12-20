# Integration

Only the designated integrator publishes to the integration branch. In this guide `main` means that branch. Use Zafir `CONCURRENCY.md` for route selection, evidence, trailers, conflict decisions, metrics and completion. Preserve original commits. Never rebase or squash. Keep the branch unchanged on failure.

## Select the route

Before Step 5.6 or Step 5.7, confirm the route with the lead. Exclude provisional candidates until [formal admission](parallel.md#formal-admission).

| Condition | Action |
|---|---|
| Concurrent slices share a single exclusive gate lease | Default to the [merge queue](#merge-queue). |
| No other execution and main unchanged since work started | Use the Zafir sequential shortcut. Check both conditions again before integration. |
| Other slice or investigation | Prepare the branch before Step 5.6. After normal Phase 3 compare the proposed merge with the verified tree. |
| Short path | Follow its verification and review requirements. Keep any assigned batch. Otherwise use the shortcut or individual integration. |

For any update, preserve `base`. Reconcile shared records by ID with Zafir's safe update procedure even for clean merges. Generate the applicable files again. Validate the result. Resolve conflicts within approved scope only. Record files, decisions and reasons. Check incoming effects on consumers and dependencies. Obtain the required independent integration review.

## Merge queue

1. Accept a gate request only after Step 5.7. Acquire the host lease. Apply [holds](../implementation/implementation.md#serve). Update the slice from current main. Return a code conflict to the lead.
2. Freeze the combined commit after reconciliation. Run Step 5.6 on that exact commit. In parallel, an independent reviewer checks the update and overlapping files. A failed check or unresolved decision prevents publication.
3. Recheck both revisions. If only main moved, repeat the update, gate and integration review under the lease. If the candidate changed, return it for reassessment from queue step 1. Integrate the verified commit with `git merge --no-ff` when both still match. Release the lease and all holds on every exit.
4. Send the integration SHA to the lead. Collect Phase 3 evidence. Commit documentation and evidence only on main after validation. Hold dependents until [completion](#completion).

## Individual integration

Use the Zafir verification evidence rules. Compare the actual combined tree, including records, against the last passing run. For valid identical results, reuse the proof. For eligible documentation changes, also run document validators. For changed executable inputs, conflicts or uncertainty, run the whole gate. Recheck candidate and main immediately before publication. Repeat the affected checks if either changed.

Use `git merge --no-ff` with applicable trailers. Only the Zafir single-commit simplified refactor exception permits an individual fast-forward. Outside the queue, use a batch for eligible ready changes under the Zafir routing rules. Never wait for a future batch.

## Code batches

1. Freeze the reviewed candidates and their required evidence. Create the [batch branch](../references/naming.md#table) from current main. Merge each candidate with `--no-ff` and applicable trailers. Reconcile after each merge.
2. Give an independent reviewer all resolutions, manual edits and overlapping files. Check behavioural conflicts even after clean merges. Apply the Zafir decision rules before proceeding.
3. Run focused checks and one whole gate on the combined result. On failure, preserve main. Identify the cause. Return the affected work. Rebuild without it or integrate individually if the cause is unclear.
4. Add a documentation-only batch closure commit with the required trailers, notes, states, evidence and metrics. Validate it. If main changed, merge it into the batch. Then repeat from step 2. Otherwise publish by the permitted batch method.

## Documentation batches

Group validation work when useful. Keep one separate Phase 1 commit per slice on main between integrations. Check the approval against the identified content. Apply approved files and proposed updates by ID. Preserve unrelated fields. Validate the final documents and confirm the current main tip before committing. Record each published SHA as that slice's `base` in its first Phase 2 commit.

For queued Phase 3, publish the required completion commit after integration. Keep feature closure separate. Never classify executable inputs as documentation by path alone.

## Completion

Confirm Z3, including the integration SHA, required phase commits, reviews, passing combined-tree evidence and the authoritative register. Recompute direct and indirect dependents. Release eligible work immediately. For a bug, check the short-path commits and gate instead. Notify the lead by thread and record the result once. Push only under explicit authorisation covering that operation. Report any required push still pending.

## Cleanup

After acceptance, confirm the authority to remove the worktree. Stop the agent. Remove its membership. Check each worktree for pending work and ancestry in main. Remove only clean, contained worktrees with `herdr worktree remove --workspace <id>` or `git worktree remove`. Keep branches. Report uncontained preparation snapshots, dirty checkouts and unresolved work. Never force removal or close a workspace group.
