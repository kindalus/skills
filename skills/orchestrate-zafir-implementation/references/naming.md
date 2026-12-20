# Naming

Use this table for orchestrated work. Check existing ownership, HEAD and pending changes before reusing a name. Create a new slice branch at its published Phase 1 base. Merge updates without moving that base.

## Location

Create worktrees under `<repo>/.worktrees/<name>`. The variable `<repo>` identifies the root of the main checkout.
Start Herdr worktree operations from that checkout. Keep the job directory `J` and run directories outside the repository.

Use `scripts/preflight.sh --project <repo> --check` to check the local exclusion.
Without `--check`, the script adds `/.worktrees/` to `<repo>/.git/info/exclude` if all other checks pass and the entry is missing.
Do not change `.gitignore`.

Keep live worktrees out of cleanup. Never use `git clean -x` or `git clean -X` on the main checkout. Follow [Cleanup](../integration/integration.md#cleanup) after acceptance.

## Table

| Variable | Meaning | Example |
|---|---|---|
| `<slice>` | Slice ID in lowercase | `s567` |
| `<task>` | Short task name from the Slice Lead | `t01` |
| `<ID>` | Bug ID from the register | `BUG-0071` |
| `<id>` | Bug ID in lowercase | `bug-0071` |
| `<n>` | Number | `2` |

For a review checkout, remove the `<slice>-` prefix from the task ID. Use lowercase letters.
Use `slice` for a review of the complete slice. The suffix `-r<n>` identifies the review revision.

| Element | Worktree | Branch | Herdr agent | Pane title | Workspace / tab |
| --- | --- | --- | --- | --- | --- |
| Slice | `.worktrees/<slice>` | `slice/<slice>` | — | — | workspace label and tab `<slice>`, opened from the repo's workspace |
| Implementer lead | the slice worktree | — | `<slice>-lead` | `<slice> · lead` | tab `<slice>` |
| Task | `.worktrees/<slice>-<task>` | `task/<slice>/<task>` | — | — | — |
| Review checkout | `.worktrees/<slice>-review-<task>-r<n>` | — (detached) | — | — | — |
| Preparer | `.worktrees/<slice>-preparation` | `prep/<slice>` | `<slice>-preparer` | `<slice> · preparer` | workspace label and tab `<slice> · preparation`, open while the preparer works and holding its pane, so the owner can follow it |
| Orchestrator | — | — | `orchestrator` | `orchestrator` | tab `Orchestrator` |
| Spokesperson | — | — | `spokesperson` | `spokesperson` | a pane of tab `Orchestrator` |
| Consultants | — | — | `consultant-claude`, `consultant-codex`, `consultant-agy` | `consultant-<cli> · free` or `consultant-<cli> · <slice>` | tab `Consultants` |
| Bug | `.worktrees/<id>` | `bug/<ID>` | — | — | workspace label and tab `<id>`, opened from the repo's workspace |
| Bug executor | the bug worktree | — | `<id>-executor` | `<id> · executor` | tab `<id>` |
| Batch | `.worktrees/batch-<n>` | `integ/batch-<n>` | — | — | workspace `batch-<n>`, closed at the end |
| Admission | `.worktrees/<slice>-admission`, detached | — | — | — | — |
| Setup window | `.worktrees/<slice>-setup`, detached at the preparation revision, with only declared setup inputs | — | — | — | — |

## Applying it

1. Run `herdr pane rename <pane_id> "<title>"` when the agent starts. Repeat this step when the assignment changes.
2. For a consultant, use `· <slice>` during an assignment. Restore `· free` at release.
3. Use `herdr worktree create --cwd <repo>` or `herdr worktree open --workspace <repo workspace>` from the repository workspace.
4. Do not use `herdr workspace create --cwd <worktree>`. This command creates a separate workspace outside the repository group.
5. For a detached checkout, run `git -C <repo> worktree add --detach <path> <sha>`. Then use `herdr worktree open`.

Subagents use only the worktrees that the Slice Lead assigns.
