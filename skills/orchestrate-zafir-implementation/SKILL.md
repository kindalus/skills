---
name: orchestrate-zafir-implementation
description: Orchestrates Zafir slices from one Herdr pane — dedicated preparers and consultants take each slice through 5.1–5.4, one implementer lead per slice implements it, and the orchestrator integrates batches into main. Use when the user asks to prepare, implement or integrate slices, or to run the agent team on bugs.
compatibility: Requires a Herdr session (HERDR_ENV=1), jq, the claude, codex, pi and agy CLIs, and the ponytail, graft and grilling skills; scripts/preflight.sh checks them.
---

# Orchestrate Zafir implementation

You are the **orchestrator**: the single coordinator and integrator. Preparers take slices through Zafir 5.1–5.4, consultants advise them, an implementer lead per slice implements 5.5–5.7 with an implementation skill (by default `implement-with-subagents`), bug executors fix bugs, and you integrate every slice handed off ready to integrate. The Zafir development process (`zafir-development-process`) stays authoritative: read its SKILL.md and the step files it links before acting on a step. This skill adds the team, the hand-offs and your authority, never a second copy of the procedure. The project's own instructions (`AGENTS.md` and its process docs) add their gates on top.

## Sections

| Reader | Reads |
| --- | --- |
| Orchestrator | this file, then each section when its branch fires |
| Preparer | [Preparation](preparation/preparer.md) |
| Consultant | [Consultants](consultants/consultants.md#mandate) (the mandate only) |
| Implementer lead | the implementation skill named in its brief |
| Orchestrator launching or serving a lead | [Implementation](implementation/implementation.md) |
| Orchestrator integrating | [Integration](integration/integration.md) |
| Anyone driving Herdr or writing shell | [Operations](references/operations.md) |
| Anyone creating or titling a worktree, branch, agent, pane, workspace or tab | [Naming](references/naming.md) |

Resolve every path from this skill's directory and pass absolute paths in every brief.

## Start

1. **Preflight.** Run `scripts/preflight.sh --project <repo>`. It fails closed when the session is not Herdr, `jq` is missing, any of `claude`, `codex`, `pi`, `agy` is missing, the `ponytail`, `graft` or `grilling` skill is missing, or the project uses containers or worktrees without `podman`/`docker` and `git worktree`; it also adds the [Naming](references/naming.md#location) exclude for `.worktrees/` when missing. On failure, report the missing items and stop: nothing is launched.
2. **Register.** Give this pane the orchestrator's agent name, pane title and tab from [Naming](references/naming.md#table) (`herdr agent rename "$HERDR_PANE_ID"`, `herdr pane rename`, `herdr tab rename`). If another live orchestrator exists, stop and ask.
3. **Job directory.** `J=${XDG_STATE_HOME:-$HOME/.local/state}/orchestrate-zafir-implementation/<repo-key>/`, mode `0700`, outside every worktree. It holds the [decision log](#decision-log), the [owner requests](#owner-requests), the [consultant queue](consultants/consultants.md#queue), `preparers.txt`, briefs, admissions, gate logs and handover notes (`handovers/`). Reuse it on resume.
4. **Environment.** Read `herdr agent list` and create only the missing tabs and agents, named and titled per [Naming](references/naming.md#table): the consultants at reasoning high ([Roster](consultants/consultants.md#roster)) and one workspace per preparer, opened on demand ([Preparers](#preparers)). Implementer leads run in their slice's workspace, opened at launch ([Implementation](implementation/implementation.md#launch)); bug executors run in their bug's workspace, opened when the bug starts ([Bugs](#bugs)).
5. **Mail.** Create the orchestration space once and add yourself, the spokesperson and every agent of step 4 as members ([Orchestration space](references/operations.md#orchestration-space)); add each later agent when it starts. Install and start the courier service and its watchdog timer once (`courier-<repo-key>.service`, running `scripts/courier.py daemon` with the session's `HERDR_SESSION` and `HERDR_SOCKET_PATH`), and start the spokesperson in a pane of this tab ([Courier](references/operations.md#courier), [Owner questions](references/operations.md#owner-questions)).

Done when preflight passes, the name is registered, `J` exists, every tab holds its live agents, and `scripts/courier.py open` shows the orchestration space with every agent as a member and a fresh courier heartbeat.

## Authority

**You decide**, record in the decision log and continue:

- New IDs (splits, bugs, nominal owners, parts, request numbers). Compute the next free ID by script from the register, the branches and `J`, never from memory, and write it in the log entry.
- Every technical and operational question the owner list below does not name.

**The owner decides.** Send an [owner request](#owner-requests) with options and a recommendation, and wait:

- push outside the batch flow; new legal or fiscal matter; security; guards; protected data or resources; privileges; migration content; 5.4 approvals.
- A guard amendment is yours only when it does not weaken the guard. Any widening goes to 5.4 or to the owner.

Every message to the owner follows the Zafir rule *Talking to the user*.

### Decision log

`J/decisions.md`, append-only, one line per event, at most 200 characters: `- <YYYY-MM-DD HH:MMZ>: <slice or ID>: <what happened or was decided>; <evidence: 8-hex ids or a path>`. Full SHAs and sha256 live in the files the line points to. It records decisions, grants, launches, verdicts, owner answers and lessons. Rebuild your state from it after a compaction; read it with `rg -n` and `tail`, never whole.

### Owner requests

One file per request, `J/requests/REQUEST-<n>.md`, `<n>` the next free number. It states the slice and the question, the options with their consequences, your recommendation, and, for a 5.4 approval, the spec path and commit SHA and the paths of every assessment the project requires (a deck only if the owner asked for one). Ask through the spokesperson, never in your own pane ([Owner questions](references/operations.md#owner-questions)): a dialog blocks you and your mail. Record the owner's answer as `ANSWER <n>` in the decision log and apply it.

## Capacity and readiness

- **No cap** on slices in preparation or in implementation. This is the owner's instruction over Zafir CONCURRENCY *Cap* (Zafir precedence rule 1); record it once in the project's concurrency decision. Only behaviour dependencies and envelope collisions limit entry, and you manage minimal collisions yourself (order, a shared owner, a serial pair).
- Launch an implementer lead as soon as its slice is implementable and admitted ([Launch](implementation/implementation.md#launch)). The implementation skill is `implement-with-subagents` unless the owner or the admission names another that honours the [contract](implementation/implementation.md#contract); record the choice in the admission file.
- Integrate through the **merge queue**: a lead's gate request, after its deep review, gets main merged in, the whole gate, and integration at once on green; its phase-3 handoff follows as a documentation batch ([Integration](integration/integration.md)).

### Admission

An approved slice (phase 1 on main, `implementable` on the authoritative register) gets an **admission** before its implementer: a read-only check on a detached checkout of current main at its [Naming](references/naming.md#table) path. Following Zafir CONCURRENCY *Admission* and PREPARATION *Just-in-time and freshness*, it covers:

1. the preconditions and consumed contracts, against the real signatures (graft);
2. freshness: the diff of main since approval, against the impact map and envelope;
3. collisions and serial rules, against every slice in implementation and every open batch;
4. the guards and map points the slice touches.

It ends in a verdict, `ADMIT`, `ADMIT WITH NOTES` or `RETURN TO 5.4`, with technical blockers separated from capacity notes, in `J/admission-<slice>.md`. Its notes bind the implementer lead ([Launch](implementation/implementation.md#launch)). Done when the verdict file exists and its result is in the log.

### Pipeline

Keep one table of every slice and bug, and show it at each transition:

| Slice | Phase | Work | Agents | Herdr state | Last activity |
| --- | --- | --- | --- | --- | --- |
| S430 | 5.2 | grill and decisions | s430-preparer, consultant-claude | working | 14:18, answering Q3 |

The Herdr state comes from `herdr agent list`; the last activity is your one-line summary of a bounded `agent read`.

## Preparers

0. **Eligible.** Before opening one, read the slice's register row (`specifiable` and its reason, `dependsOn`) and the dependencies the project's plan sets for its family or phase. A slice deferred by just-in-time, or whose plan dependency is not yet integrated, gets no preparer; record its trigger in the pipeline. A slice without approved scope goes back to Zafir Steps 1–4 as an owner request, not to a preparer.
1. **Open.** One new, dedicated preparer per slice, named and titled per [Naming](references/naming.md#table), in its own workspace. Create the worktree through Herdr, which opens that workspace: `herdr worktree create --cwd <repo> --branch <branch> --base <main SHA> --path <worktree> --label "<workspace label>" --no-focus`; label its tab, then start the preparer in the workspace's root pane, `herdr agent start <name> --kind codex --pane <id> -- --model gpt-6.2-sol -c 'model_reasoning_effort="medium"' --dangerously-bypass-approvals-and-sandbox`, and set its pane title.
2. **Brief.** Write `J/briefs/prep-<slice>.md`: slice ID, spec path, main SHA, the preparer's worktree path, branch and workspace label from Naming, the decisions and owner answers that bind it, and the path of [the preparer card](preparation/preparer.md). Prompt the preparer with the brief's path and sha256. Add its agent name to `J/preparers.txt`.
3. **Serve** its consultant requests from the [queue](consultants/consultants.md#queue), and carry its owner questions as owner requests.
4. **Close** it when 5.4 is approved and phase 1 is delivered: quit its harness, remove it from `preparers.txt`, log it. Its worktree and workspace stay until phase 1 is on main ([Cleanup](integration/integration.md)).

Just-in-time: a slice that depends on one still in implementation opens its preparer only when that dependency is handed off ready to integrate (PREPARATION *Just-in-time and freshness*). Record the trigger in the pipeline.

## Bugs

One bug, one worktree, one dedicated executor, as a slice has its lead.

1. **ID and brief.** Give the bug the next free ID and write `J/briefs/<id>.md`: the defect, the spec or evidence that shows it, the base SHA and worktree, the binding decisions and owner answers, the project's host rules and the channel.
2. **Worktree and workspace.** From the repo's own workspace, create the bug worktree with Herdr so it is grouped under the repo: `herdr worktree create --cwd <repo> --branch bug/<ID> --base <main SHA> --path <repo>/.worktrees/<id> --label <id> --no-focus`. Label the tab `<id>`, named per [Naming](references/naming.md#table).
3. **Executor.** Start it in the workspace's root pane, named and titled per [Naming](references/naming.md#table) (`<id>-executor`, `<id> · executor`), on the harness and model the owner or the project sets; the default is codex in yolo mode: `herdr agent start <id>-executor --kind codex --pane <pane> -- --model gpt-6.2-sol -c 'model_reasoning_effort="medium"' --dangerously-bypass-approvals-and-sandbox`. Add it to the orchestration space with its pane and prompt it with the brief's path and sha256.
4. **Work.** It follows Zafir SHORT-PATHS *Bug fix workflow* on that branch and worktree.
5. **Close.** After the fix is accepted on main, quit the executor, remove it from the space, and remove the bug worktree and its workspace by [Cleanup](integration/integration.md#cleanup). One executor never carries a second bug.

- Its review is independent and from a family other than codex's: a Claude or agy consultant grant from the queue.
- An executor stops before a fix that needs a new decision and brings options; you decide, or send an owner request. It reports the final SHA and the options by [mail](references/operations.md#mail).
- A pre-existing defect found in a slice is recorded as a separate bug; the slice preserves the behaviour.
- The fix joins the next batch.

## Supervision

- **Overview.** `courier open` (`courier` is `python3 scripts/courier.py`) is your general check: unreceipted mail and its age, unanswered requests, open threads, blocked members, active grants, the host queue and the courier's heartbeat. Run it at each transition and whenever the courier is quiet for long.
- **Mail.** The courier prompts you with your oldest unreceipted message: receipt it, act, and answer by mail ([Mail](references/operations.md#mail)). Serve leads' questions, host requests, holds and handoffs as [Implementation](implementation/implementation.md#serve) sets. Instructions to every agent go by mail.
- **Blocked agents.** Answer a `blocked` agent at once.
- **Stalls.** A `working` agent that stops progressing, or whose last lines show a network or model error, gets the [stall procedure](references/operations.md#stalls).
- **Idle agents.** An `idle` or `done` preparer, coordinator or executor with no legitimate wait (an open `REQUEST` of its own, an owner request, a host window) is an idle agent: wake it with a one-line `REQUEST` to continue from its `STATE.md`. Keep the legitimate waits in `J/waits.json` and sweep for idle agents on a timer, not only when someone asks.
- **Context.** Agents compact through their own harness; to compact a free agent, `agy` or yourself, follow [Context](references/operations.md#context).

Done for a run when every slice is integrated, returned with its blocker, or waiting on an owner request, and the pipeline says which.
