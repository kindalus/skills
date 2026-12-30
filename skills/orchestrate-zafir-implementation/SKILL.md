---
name: orchestrate-zafir-implementation
description: Coordinate Zafir preparation, admission, implementation, review and integration across Herdr workspaces. Use when the user requests orchestration of slices or a team for bug fixes.
compatibility: Requires Herdr, Linux process information, Courier and the project tools checked by scripts/preflight.sh.
---

# Orchestrate Zafir implementation

You are the designated integrator. Coordinate work across slices. The Slice Lead manages one slice. Only the integrator publishes to the integration branch, called `main` here.

Use `zafir-development-process` as the source of process rules. This guide follows 2026-12-20. Apply Step 0 and project instructions. Verify the process version before launch. Pass its path to every worker. Keep the original version for work already in Step 5.5. Apply `PRECEDENCE.md` to conflicts. Preserve approved decisions and existing work.

## Sections

| Reader | Reads |
| --- | --- |
| Orchestrator | this file and the sections needed for the current action |
| Preparer | [Preparation](preparation/preparer.md) |
| Consultant | [Consultants](consultants/consultants.md#mandate) (the mandate only) |
| Implementer lead | the implementation skill named in its brief |
| Orchestrator launching or serving a lead | [Implementation](implementation/implementation.md) |
| Orchestrator integrating | [Integration](integration/integration.md) |
| Anyone driving Herdr or writing shell | [Operations](references/operations.md) |
| Anyone creating or titling a worktree, branch, agent, pane, workspace or tab | [Naming](references/naming.md) |

Resolve skill resources from this directory and project paths from the repository. Pass absolute paths in briefs.

## Start

1. **Check the host.** Run `scripts/preflight.sh --project <repo> --check`. Add `--require <cli>` for each selected harness beyond Claude, including later launches. Confirm the selected skill paths. If the local worktree exclusion is the only missing item, run the same preflight without `--check` and verify it again. Follow [Naming](references/naming.md#location) for the local exclude. Before launch, verify Courier has Linux `/proc` access and the required user service and watchdog. Resolve missing prerequisites before starting agents.
2. **Recover ownership.** Check `herdr agent list` and the live orchestrator. Never start a second coordinator. Register this pane, title and tab by [Naming](references/naming.md#table).
3. **Recover state.** Use `J=${XDG_STATE_HOME:-$HOME/.local/state}/orchestrate-zafir-implementation/<repo-key>/` outside worktrees, mode `0700`. Reuse the existing job directory. Check decisions, open requests, the register, branches, worktrees, active grants and leases before relaunching anything.
4. **Connect the team.** Start the spokesperson and required agents in their assigned panes. Follow [Operations](references/operations.md#orchestration-space) to create or resume the space, register each member and verify the [service heartbeat](references/operations.md#courier). Start preparers, consultants and leads on demand. Use authorised harnesses, models and permissions.
5. **Resume.** Check `python3 scripts/courier.py open`. Reconcile unanswered mail with live work and the last confirmed result. Continue from the first incomplete action.

## Authority

Resolve technical and operational choices within the approved scope under Zafir `ROLES.md`. Allocate new IDs by checking the register, branches and job directory. Preserve approvals and history.

Refer product, priority, scope, legal, fiscal, security, access, protected data, migration, guard and difficult-to-reverse decisions to the owner where required. Obtain explicit Step 5.4 approval. Apply amendment classes only within their authorised limits. Push only with applicable authorisation. Continue independent work while a decision is pending.

### Decision log

Append dated decisions, ownership transfers, verdicts and recovery points to `J/decisions.md`. Cite the evidence path and revision. Keep full hashes at the source. Reuse Courier receipts and existing register notes. The operational log never replaces required project records.

### Owner requests

Group independent questions in a decision round. Use `J/requests/REQUEST-<n>.md` with affected IDs, options, consequences and a recommendation. For approvals, include each Markdown path, exact version, scope, exclusions and required assessments. Use the [spokesperson](references/operations.md#owner-questions). Record the answer and scope once. Check each approval separately. A joint approval never authorises concurrency.

## Capacity and readiness

Use sequential execution by default. Apply Zafir `CONCURRENCY.md` prerequisites, capacity units and collision checks before every concurrent launch. Reuse documented user authorisation within scope. Reduce capacity when resources require it. A priority alone does not create a dependency.

Check [early parallel work](integration/parallel.md) only for a recorded exception. Never infer permission from spare capacity. Use [Implementation](implementation/implementation.md#launch) to start the lead with `implement-with-subagents` by default and [Integration](integration/integration.md#select-the-route) for route selection.

### Admission

Check current main in a detached [admission checkout](references/naming.md#table). Verify the authoritative row and the approved Phase 1 commit. Confirm all actual dependencies are officially `done` and `implementable.value = true`. Check the approval against the current scope, contracts, guards and consumers. Apply Zafir freshness rules. Recheck collisions, host limits and ownership. Use separate branches, worktrees and mutable test resources. A shared function, rule, guard or migration requires serial execution. Reassess new dependencies immediately.

Use `J/admission-<slice>.md` to record the checked revisions, outcome, binding notes and references. Reuse a valid assessment if the inputs still match.

| Outcome | Action |
|---|---|
| `ADMIT` or `ADMIT WITH NOTES` | All conditions pass. Launch one lead. Notes cannot waive blockers. |
| `WAIT` | Record the blocker and trigger. Reassess when it changes. |
| `RETURN TO 5.4` | Obtain the required amendment. Route architecture changes to Step 3.1 first. |

A [provisional brief](integration/parallel.md) grants no formal admission. Never launch two leads for the same slice.

### Pipeline

Track ID, current action, owner, last verified activity and next trigger. Use Courier and Herdr state. Report changes, blockers and results. Show the full table on request or when needed to decide. Do not copy the register into the pipeline.

## Launch helper

Use [scripts/launch.py](references/launch.md) for preparers and Slice Leads. Write the brief before launch. The launcher manages the worktree, Herdr session, Courier registration and first prompt. For an interrupted start, follow [Relaunch](references/launch.md#relaunch). Confirm eligibility before launch. Use unattended permissions only when authorised.

## Preparers

1. Check `specifiable.value`, scope, current ownership and direct and indirect dependencies. If a dependency is in progress, wait for its Phase 3 or integration. Apply [early preparation](integration/parallel.md) only if the user authorised it. A blocked slice keeps its place.
2. Write `J/briefs/prep-<slice>.md`. Include the ID, specification, process path, full main SHA, [worktree path](references/naming.md#table), binding decisions, pinned inputs and [preparer card](preparation/preparer.md).
3. Use the [launcher](references/launch.md) with role `preparer`. Confirm the first reply and the entry in `J/preparers.txt`.
4. Serve [consultant requests](consultants/consultants.md#queue) and owner questions. At handoff, verify the approval. Then [publish Phase 1](integration/integration.md#documentation-batches). Update ownership and membership. Apply the cleanup rules before removing worktrees.

## Bugs

One bug, one worktree, one dedicated executor, as a slice has its lead.

1. Allocate an ID. Write `J/briefs/<id>.md` with the symptom, expected behaviour, evidence, base, decisions, host rules and channel.
2. Start one executor on `bug/<ID>` from main in the [bug workspace](references/naming.md#table). Register its pane. Send the path and hash of the brief.
3. Use Zafir `SHORT-PATHS.md`. Reproduce the failure. Confirm the cause. Commit the failing regression test. Verify the fix. Review the result. Commit the verified fix. Reassess risk. Use independent review for concurrent work. Also require independent review if the evidence does not confirm Lite impact. Apply any stricter project rule.
4. Route the verified fix through [integration](integration/integration.md). Report the accepted SHA or blocker. Use [cleanup](integration/integration.md#cleanup).

## Supervision

1. Run `python3 scripts/courier.py open` at each transition and after a long interval without messages.
2. Check pending mail, request age, open threads, blocked members, grants, the host queue and the Courier heartbeat.
3. Read the oldest message without a receipt. Record the receipt before you act. Follow [Mail](references/operations.md#mail) and [Serve](implementation/implementation.md#serve).
4. If an agent reports a blocker, identify the cause. Resolve it within your authority or refer it to the decision owner.
5. If progress stops or an error occurs, follow the [stall procedure](references/operations.md#stalls).
6. Check outstanding assignments periodically. Respect pending decisions, host windows, dependency waits, completed handoffs and holds.
7. If an action is overdue, send one `REQUEST` with the last verified checkpoint. Check the receipt before another attempt.
8. Let agents manage automatic compaction. For manual recovery, follow [Context](references/operations.md#context).

End the run only when each item meets one of these conditions.

- The authoritative register confirms completion.
- The responsible agent returned the item with a blocker.
- The item requires a specific decision from an identified person.

Record the next action for each unfinished item. A provisional result does not establish completion.
