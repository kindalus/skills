# Implementation

The orchestrator coordinates one Slice Lead per admitted slice. The lead delegates implementation and returns evidence. The default skill is `implement-with-subagents`. An alternative must follow the same contract.

## Contract

- Use the assigned worktrees and [mail](../references/operations.md#mail). Acknowledge requests before acting. Use `REQUEST` for decisions and host work. Keep the slice thread separate from owner decision threads. Use `DELIVERY` for results.
- Follow the project host rules. Respect holds. Resolve technical choices within scope. Refer owner decisions through the orchestrator. Stop affected work while a decision is pending.
- Follow Zafir `IMPLEMENTATION.md`. Review tasks only when requested by the project. Apply the independent review rules. Report the measured size against any applicable limit after refactoring.
- Confirm the [route](../integration/integration.md#select-the-route) before the final GREEN. For normal integration, deliver the verified and reviewed Phase 3 candidate. For the queue, deliver the reviewed candidate for Step 5.6 and supply Phase 3 evidence after integration. Never publish to main as a lead.
- Report revision, tree, evidence references, blockers and next action. Include RED and omission evidence where applicable. Use investigation criteria for investigations. A provisional assignment stops at the [early work boundary](../integration/parallel.md).

## Launch

1. Check the current [admission](../SKILL.md#admission) and ownership. For a new slice branch use the published Phase 1 `base`. If necessary, merge the integration commit that the integrator checked at admission. Preserve the original base. Resume an existing branch only after checking its HEAD and pending changes.
2. From the repository workspace use `herdr worktree create --cwd <repo> --branch slice/<slice> --base <base> --path <repo>/.worktrees/<slice> --label <slice> --no-focus`. For an existing checkout use `herdr worktree open --workspace <repo workspace> --path <worktree> --label <slice>`. Follow [Naming](../references/naming.md#table).
3. Write `J/briefs/impl-<slice>.md`. Include the process version, skill path, specification path, base and current commit ID. Include the route, workspace, admission evidence, decisions, host rules and thread. Add the handover or provisional instructions when applicable. Identify existing evidence by path and SHA-256 hash.
4. Start the lead in the workspace root pane with the authorised harness and model. Register the lead and pane in the orchestration space. Send the brief path and hash. Confirm HEAD, plan and any required estimate in the first delivery.

## Serve

- Answer technical questions within the mandate. Relay unresolved owner decisions. Record the answer once and cite it.
- Schedule shared resources through the [host queue](../references/operations.md#host-queue). Return the command, revision, result and log references. Allow isolated focused checks under the project rules.
- Before an exclusive window, send holds to affected leads. Wait for acknowledgement and confirmation that conflicting runs stopped. Release every hold on success, failure or cancellation.
- A queue gate request starts [integration](../integration/integration.md#merge-queue). A normal Step 5.6 request only verifies the prepared candidate. Never publish on that request alone.

## Close

After acceptance, notify the lead once. Coordinate [cleanup](../integration/integration.md#cleanup). Preserve any unresolved work.

## Handover

Pause at a safe point. Record branch, SHA, pending edits, tasks, decisions, evidence, worktrees, host requests and risks in `J/handovers/handover-<slice>.md`. Preserve provisional pins and holds. Confirm the previous writer has stopped before transferring ownership. Give the successor the note path and hash. Verify the live state before resuming.
