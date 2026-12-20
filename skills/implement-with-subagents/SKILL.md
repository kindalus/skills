---
name: implement-with-subagents
description: Prepare or implement one Zafir slice with native subagents in Claude Code or Codex. Use for a standalone slice or a lead reporting to an orchestrator. Follow the selected integration route.
compatibility: Requires native subagents, Git worktrees and zafir-development-process. Herdr is optional.
---

# Implement with subagents

The **Slice Lead** owns one slice. Delegate test writing and implementation to native subagents. Give each a task, approved inputs, allowed paths, expected result and stop conditions. Verify the returned diff and test results before the next dependent task. The integrator owns admission, the authoritative register and integration.

Use the applicable `zafir-development-process` revision. This guide follows 2026-12-20. Keep the original version for a slice already in Step 5.5. Resolve the process path once. Read its `SKILL.md`, the project instructions and only the referenced procedures needed for the current action. Apply `PRECEDENCE.md` to conflicts.

## Start

1. Apply Zafir Step 0. Confirm the slice, owner, integration branch, approved version, register row, current HEAD and pending work. Resume at the first incomplete action. Preserve unrelated changes.
2. Identify the **requester**. In an orchestrated run, use the orchestrator and the thread in its brief. In a standalone run, use the user and identify the integrator. A relay cannot approve on the user's behalf.
3. If Phase 1 is missing, follow [Preparation](PREPARATION.md). For a preparation-only request, stop after delivery. For an investigation, use the approved method and existing commands under `SLICE-DISCIPLINE.md` instead of all three Step 5.5 stages. Record findings in Phase 2. Continue with verification and review in the selected order.
4. For implementation, verify the separate Phase 1 commit on the integration branch. Keep its ID as `base`. Apply Zafir migration rules to older work. Check the current approval, freshness, all dependencies, readiness and capacity under `CONCURRENCY.md`. Resolve collisions. Admit only with `implementable.value = true` and all actual dependencies officially `done`. A brief alone cannot grant admission. Only the [provisional procedure](#provisional-work) can start isolated work earlier.
5. Confirm the integration route with the integrator before the last GREEN. If the route changes, recheck the commit and review requirements.

## Worktrees

Use the assigned checkout. Otherwise create `slice/<slice>` at the published Phase 1 `base` under `<repo>/.worktrees/<slice>`. If necessary, merge the integration commit that the integrator checked at admission. Keep `base` unchanged. Check existing ownership, branch and HEAD before reuse. Use lowercase slice IDs. Exclude `/.worktrees/` through the common Git directory's `info/exclude`.

| Purpose | Directory under `.worktrees/` | Branch |
|---|---|---|
| Preparation | `<slice>-preparation` | `prep/<slice>` |
| Setup | `<slice>-setup` | Detached |
| Independent task | `<slice>-<task>` | `task/<slice>/<task>` |
| Review | `<slice>-review-<task>-r<n>` | Detached |

Use `git worktree add` outside Herdr. Under Herdr, follow the orchestrator's Naming and Operations guides. Open branch worktrees from the repository workspace. Use `git worktree add --detach` for a detached checkout, then `herdr worktree open`. The lead is `<slice>-lead`. Use the assigned worktrees only. Never edit the integration checkout as a worker.

## Implementation

Follow Zafir `IMPLEMENTATION.md` and `SPEC-LAYOUT.md` for Steps 5.5–5.7. Use the [review method](#review-method) at the step specified in the [route](#verification-and-handoff). The project profile controls commit combinations. Impact and risk determine the slice lane.

1. **Plan.** Map each approved scenario to tests and tasks. Assign write scope and test order. Include any required handover material. Send HEAD, plan and any requested estimate in the first delivery. Use one writer per checkout. Use separate task checkouts only for isolated drafting or tests. Create Phase 2 commits on the slice branch and verify the combined result.
2. **RED.** Write all planned tests before production behaviour. Follow the skeleton and test plumbing rules. Fix build and setup failures. Classify each result as causal, non-causal or already green. Record the observed reason. Commit the tests and RED summary together. Include the plan, `base` and required register updates by the first Phase 2 commit.
3. **GREEN.** Implement one rule at a time. Group only related failures requiring the same change. Run selected and previously passing tests on the same candidate. Explain incidental passes. For each fact without causal proof, temporarily remove the applicable behaviour. Confirm the expected failure. Restore the behaviour. Verify that the test passes. Keep required guard and structural checks. Follow the Zafir commit sequence.
4. **Refactor.** Once all slice tests pass, apply `ponytail` before verification and review. If code changes, rerun all slice tests and commit the refactoring separately. Otherwise record the outcome once and reuse results only if coverage and inputs remain valid. Apply documented project size limits. Report a remaining excess with its cause. Do not invent a ceiling.

## Review method

Task reviews apply only when the project requests them. At Step 5.7 apply `ROLES.md`. Concurrent work, Local and Transversal require independent review. Sequential Lite permits self-review. For delegated review, start a fresh session with an eligible independent subagent.
Supply the process, applicable specification, work and evidence. Exclude the author's conclusions. Review from `base`, including untracked changes and interactions with incoming work. Record identity, version, findings and outcome. Verify corrections. Limit follow-up only when Zafir permits it. Escalate unresolved blockers.

## Verification and handoff

| Route | Order |
|---|---|
| Normal | Coordinate branch preparation with the integrator. Run Step 5.6 on the prepared tree. Complete Step 5.7. Repeat the gate after executable corrections. Commit Phase 3. Deliver the result for integration. |
| Merge queue | Complete Step 5.7 first. Request the queue gate. The integrator updates the branch. The integrator verifies the exact combined commit under the lease. The integrator obtains an independent review before integration. After confirmation, supply the documentation and evidence for Phase 3 on the integration branch. |

Do not run a separate pre-queue gate. Never combine Phase 3 with GREEN in the queue. For profile `lite` outside the queue, check the combined commit conditions before leaving GREEN uncommitted. If the branch needs an update merge, commit GREEN separately first.

Deliver the slice ID, route, SHA, tree, evidence references, unresolved issues and next action. Distinguish a review-ready candidate, a verified candidate and an integrated result. A pending gate has no passing result. In Phase 3 include the final specification, applicable corrections, evidence, row and notes by ID. Keep the authoritative scheduling fields intact. Preserve the worktree until acceptance. The integrator confirms Z3 before release. Never publish, rebase or force-push as the lead. Use the integrator role only under explicit delegation.

## Provisional work

Only an orchestrated brief with a recorded, scoped Zafir Rule 1 exception can authorise early parallel work. Follow the orchestrator's `integration/parallel.md`. Confirm the pinned dependency commits, approved Phase 1, isolated checkout and permitted actions. Keep `implementable.value = false` on the official row until admission. Stop before Step 5.6, queue review or implementation handoff. If an input changes or becomes invalid, stop the affected work. Report the change. Resume the normal route only after reconciliation and formal admission. Never pass provisional work to a dependent.

## Talking to the requester

- Resolve technical choices within scope. Group unresolved user decisions. Pause affected work for scope, contract, security, legal, guard or migration changes. Continue independent work.
- Follow host locks, wrappers and exclusions. Ask for shared databases, containers, browsers, fixed ports, exclusive windows and gates unless explicitly delegated. Respect holds until released. Parallel tests must use independent resources.
- With Courier, acknowledge messages before acting. Use `REQUEST` for questions or host windows and `DELIVERY` for results on the slice thread. Cite stable evidence once. Include file paths and tool-computed hashes for frozen inputs and transfers. Keep raw logs outside Git. Record commands, revision, coverage, results and source in the required evidence.
