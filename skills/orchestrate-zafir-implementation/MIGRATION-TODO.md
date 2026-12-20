# Migration to orchestrate-zafir-implementation

This checklist records earlier changes. Use [the current procedure](SKILL.md) for new work.
The owner must decide whether to remove the remaining external installation. This checklist does not authorise removal.

## Into this skill

- [x] The team moved the instructions, roles, references, scripts and tests from `implement-with-swarm` into `swarm/`. The event protocol stayed the same.
- [x] The team added Codex support to `scripts/swarmcore.py` and its tests. This included `HARNESSES`, effort levels, start arguments and the yolo flag. The default Principal configuration was `codex gpt-6.1-sol high`.
- [x] The swarm procedure put refactoring after GREEN and before the final review. It required compliance checks, guard checks and the merge from main before `SLICE_READY`.
- [x] The preparation guide adopted Steps 5.1–5.4 and completion criteria from `prepare-slices-with-agents`. The team removed Uwassi paths and references to Decision 032.
- [x] The consultant guide included start commands, context controls, queue rules and responsibilities.
- [x] The integration guide covered batches, verification, documentation and cleanup.
- [x] `SKILL.md` defined the decision log, owner requests, admission and supervision.
- [x] `skills.sh.json` listed the skill under Agent Workflows.

## Into zafir-development-process

- [x] The process specified `jq` or Python for JSON operations by ID. The team added scripts for common queries and merges.
- [x] The process required tools to calculate and verify hashes.
- [x] The process specified `graft` or `rg -n` with line ranges for Markdown and code.
- [x] The process limited shell output to approximately 40 lines.
- [x] The architecture guide recommended ports for database, clock, network and file operations.
- [x] The implementation guide put `ponytail` after all tests passed and before review.
- [x] The communication rules recommended short answers, tables and the `unslop` checks.

## Removal

- [x] On 2026-10-24, the team removed `implement-with-swarm` from this repository.
- [x] On 2026-11-20, the team removed `~/.agents/skills/implement-with-swarm` when no session was active.
- [x] On 2026-11-20, the team removed `swarm/` from this skill. The default [implementation skill](implementation/implementation.md) became `implement-with-subagents`. Courier can still read earlier `swarm/3.x` spaces.
- [ ] Before removal of `prepare-slices-with-agents` from Uwassi `.agents/skills/`, confirm owner approval. Check that no preparer still uses it.
