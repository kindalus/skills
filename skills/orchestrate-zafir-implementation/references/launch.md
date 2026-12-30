# Launch a preparer or a Slice Lead

Use `scripts/launch.py` for a new checkout. Use [Relaunch](#relaunch) to recover an existing checkout.
The launcher does not authorise work. Complete the [startup and admission checks](../SKILL.md) first.
Confirm the model, provider, effort, project trust, credentials and Courier heartbeat on the target host.

## Preview

Run from the main checkout. Set `skill` to the absolute orchestration skill path.

```sh
python3 "$skill/scripts/launch.py" preparer s606 claude anthropic sonnet high --yolo
python3 "$skill/scripts/launch.py" lead s606 pi openai-codex "$model" high --base "$phase1" --yolo
```

The default action prints a plan. Omit `--yolo` for normal tool permissions.
Use `--yolo` only for trusted work in an isolated environment. It can grant access outside the worktree.
It does not waive product approvals, admission, reviews, leases or publication rules.

## Start

1. Run in Herdr on the Linux orchestration host. Use the existing Courier space and job directory.
2. Complete the required brief before launch. Include the slice ID and full base commit ID.
   Use `J/briefs/prep-s606.md` for preparation on current main or `J/briefs/impl-s606.md` for implementation at the approved Phase 1 commit.
   Include approved provisional instructions when applicable. Use the paths in [Naming](naming.md).
3. Append `--job "$J" --launch` to a preview command. Use `--space` if the space is not `orch`.
4. Confirm the agent's first reply, HEAD, role and plan. The launcher reports prompt submission only.
   If launch stops, check the agent, pane, checkout and Courier membership before recovery.
   The launcher leaves partial work intact. Never repeat a launch to clear a trust prompt.

## Relaunch

Use `--relaunch` when a failed start left a worktree and the previous agent has stopped.
This starts a fresh CLI session. It does not restore the old conversation.

1. Check ownership, pending mail, decisions, grants, leases and the last confirmed result. Confirm the assignment is still valid.
2. Check the previous agent in Herdr. If it is working or waiting for input, resolve its state before retrying.
3. Supply the corrected profile and the original base commit. For a preparer, omit `--base` only if main still matches the brief.
4. Preview the command. Repeat it with `--launch` to execute it. Include `--yolo` only for an authorised unattended run.

```sh
python3 "$skill/scripts/launch.py" preparer s606 claude anthropic sonnet high --job "$J" --base "$original_main" --relaunch --yolo
python3 "$skill/scripts/launch.py" lead s606 codex openai "$model" high --job "$J" --base "$phase1" --relaunch --yolo
```

The launcher checks the repository, branch and ancestry. It keeps later commits and local edits.
It stops on unresolved conflicts, a live agent or an occupied workspace.
It opens a fresh tab in the worktree workspace. It never sends setup commands to an old pane.
It registers a missing member or updates the pane and generation of a previous member.
The recovery prompt identifies the original base and current HEAD. Confirm the first reply before assigning further work.
If the failed start left no checkout or branch, use [Start](#start). Inspect a branch without a checkout before recovery.

## Interactive profiles

| CLI checked | Provider and effort | Effect of `--yolo` |
|---|---|---|
| Claude Code 2.1.358 | `anthropic` or `default`, configured backend, `--effort` | `--dangerously-skip-permissions` |
| Codex 0.180.0 | Configured `model_provider` ID or `default`, `model_reasoning_effort` | `--dangerously-bypass-approvals-and-sandbox` disables sandboxing |
| agy 1.6.6 | `google` or `default`, configured backend, `--effort` | `--dangerously-skip-permissions` |
| Pi 1.12.0 | `--provider`, `--thinking` | `--approve` trusts project files for this run. Extensions can still prompt. |
| OpenCode 1.4.3 | `provider/model` and model-specific `variant` in a dedicated primary agent | `permission: "allow"` for that agent in the new pane |

For Claude and agy, provider names identify the expected native CLI. They do not switch accounts or credentials.
For OpenCode, the launcher sets `OPENCODE_CONFIG_CONTENT` in the new pane's shell. Close that pane after cleanup.
The launcher checks the interactive CLI help for the requested long options before a YOLO launch.
Claude's `--allow-dangerously-skip-permissions` only enables selection of the mode.
Codex hook trust is separate. The launcher keeps that check.
Pi's `--approve` does not disable extension prompts.
OpenCode 1.4.3 advertises `--dangerously-skip-permissions` for `run` only.
Use `opencode debug agent zafir` in the configured pane to inspect the effective model, variant and permission rules.
Tool permissions cannot override platform policies, authentication, startup trust checks or Courier identity checks.
Keep the explicit `--db` path in Courier commands. Never change pane identity to obtain access.
