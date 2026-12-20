# Status register — operation

Read [Authority](#authority) first. Then read the sections for each applicable task.

- To inspect the register or resume work, follow [Reading the register](#reading-the-register).
- Before writing, follow the [safe update procedure](#safe-update-procedure-for-a-skill) and the [applicable update rules](#how-the-process-writes-the-register).
- To validate the register, use the validation instructions in the [safe update procedure](#safe-update-procedure-for-a-skill) and the applicable schema.

If the task changes, read the additional sections before you continue.

Use [Terms](TERMS.md#terms) for process vocabulary. Apply the [register schema](REGISTER-SCHEMA.md), the [Zafir profile](ZAFIR-PROFILE.md) and the adopted [register options](REGISTER-OPTIONS.md).

## Authority

Each project has one logical register. Use `docs/specs/STATUS.json` unless the repository instructions specify another location.

The current row gives the current state. Notes describe earlier events and decisions. They cannot override the row.

Use the register to locate specifications, wiki pages and commits. Keep the detailed information in those sources.

The register on the integration branch is authoritative. Only the integrator updates it. Copies on work branches are provisional.

If the project uses Z8, read the generated register. Update the source files and regenerate the register. Never edit the generated register directly.

See [Registers and shared records](CONCURRENCY.md#registers-and-shared-records).

## Safe update procedure for a skill

Group changes due in the same commit. Preserve each decision and all required notes.
Check each transition before applying it. Reassess shared dependents together after all inputs are available.
Repeat the assessment if an input changes. Never delay a required update or combine separate approval steps.

1. Parse the register with `jq` or Python. Follow [Tool discipline](STANDING-RULES.md#tool-discipline).
2. Check `schemaVersion`, the compatibility profile, `columns`, `rules` and the declared vocabularies.
3. Locate each existing row by `id`. Never use its position.
4. Check the [state transition](REGISTER-SCHEMA.md#state-transitions) and its required approvals, assessments and evidence. If anything is missing, reject the update and identify the missing items.
5. Prepare the complete updated row. Preserve unrelated fields, row order and formatting.
6. Record each new decision under [Decision notes](#decision-notes). Recompute readiness for each changed item and all direct and indirect dependents.
7. Use a script to apply changes by ID. Check the diff before writing. For Z8, regenerate the aggregate before validation.
8. Check the invariants with the applicable method below. Resolve validation errors before publication.
9. Commit the register changes with the changes they describe. Follow the applicable commit procedure.
10. Report each changed ID, its previous and current states, the readiness reasons and the supporting evidence.

| Condition | Validation method |
|---|---|
| A compatibility profile applies. | Check the invariants through the profile mappings. Report which invariants you checked. |
| The project supplies a validator. | Run the project validator for the applicable register version. |
| A version 3 register has no project validator and the current Zafir rules apply. | Run `python3 scripts/validate_register.py <register> --current`. |
| A version 3 register has no project validator and you have not confirmed that the current rules apply. | Run `python3 scripts/validate_register.py <register>`. Check each warning against the register rules. |

Run these commands from this skill's directory. Replace `<register>` with the path to the project register.

By default, the script reports additional profile violations as warnings. Use `--current` only after you confirm that the current Zafir rules apply. This option reports those violations as errors. Both modes leave the register unchanged.

Exit code 0 means that the automatic checks found no errors. Review all warnings. Complete the checks that require manual review or Git history. For Z8, compare the regenerated aggregate with the source partitions.

`scripts/json_merge_by_id.py` replaces each matching row. Supply complete rows. Merging `table` does not add notes or recompute readiness.

For a protected merge, this optional command lists rows to reassess. It requires Python 3.9 or later.

```bash
python3 scripts/json_merge_by_id.py candidate.json rows.json --protect-register --show-affected
```

Use complete rows and the standard `dependsOn` field. The command lists changed IDs and their direct and indirect dependents once.
The list follows table order. It does not determine execution order or readiness.
Check decisions, notes and external conditions separately. Preview the diff without `--show-affected` before writing.

## How the process writes the register

Apply the [row contract](REGISTER-SCHEMA.md#row-contract) and [readiness gates](REGISTER-SCHEMA.md#readiness-gates) at each transition. Apply all matching [fixed values](#fixed-values).

### Decision notes

Record each new decision, override or deferral in a dated note. If the procedure requires a note for the same event, include the decision in that note. Do not add a second note for the same decision.

Use one note for several decisions only when the procedure groups them in the same commit and they have the same date and scope. Identify each decision and its basis. Include all affected IDs. Keep separate notes when required.

On resumption, check the current row and the [note history](REGISTER-SCHEMA.md#note-history). If the record is complete and the decision still applies, do not repeat it. Append a new note for a new decision or a correction. Keep earlier notes unchanged.

### Fixed values

| Condition | Required values |
|---|---|
| `kind` is `feature` | Set `dependsOn` to `[]`, `implementable.value` to `false` and `implementable.reason` to `"features close in Step 6"`. |
| `implementation.state` is `done` or `won't-do` | Set `specifiable.value` and `implementable.value` to `false`. Set `nextAction` to the string `"None"`. |
| Any [implementation requirement](REGISTER-SCHEMA.md#implementation-readiness) fails | Set `implementable.value` to `false`. |

Give a specific reason in each readiness object's `reason` field when its value is `false`.
Check external requirements before setting `implementable.value` to `true`. Check [admission](CONCURRENCY.md#admission) separately before execution.

### Step 2 — Feature

At the first iteration, create the register if it does not exist. Use [STATUS.template.json](assets/STATUS.template.json). The template uses schema `3.1.0` and includes Z7. Set `title`, `summary` and the project vocabularies.

Apply the [fixed values](#fixed-values) for a feature. Set these initial values.

| Field | Value |
|---|---|
| `spec.state` | `proposed` |
| `implementation.state` | `not-started` |
| `verification.state` | `undefined` |
| `specifiable.value` | `true` when specification work can start |
| `assessments.governingContext.state` | `pending` |
| `design.state` | `proposed` |
| `architecture.state` | `not-yet-created` or `consistent`, as applicable |
| `nextAction` | `brainstorm` |

Resolve `governingContext` and record the supporting references before brainstorm approval.

After approval, set `spec.state` to `approved`. Record the approval date in `spec.decidedOn`. Set `specifiable.value` to `false`. Add a note with the path to the brainstorm.

### Steps 3.1 and 3.2 — Feature

- If the architecture is consistent, set `architecture.state` to `consistent`.
- If it must change, apply Z2. Set `architecture.state` to `pending-change`. After approval of the change, set it to `changed-and-approved`.
- Set `design.state` to `approved` or `deferred`, as applicable. Record the decision date in `design.decidedOn`.
- Follow [Decision notes](#decision-notes). When the [architecture commit includes the default deferral](PLANNING.md#default-deferral-in-the-architecture-commit), one dated note can cover both decisions. For a [design deferral](SPEC-LAYOUT.md#design-deferral), identify the feature and the basis for the decision. Cite the applicable profile default or the user's explicit request or approval.

### Step 4 — Slices and investigations

Create one row for each slice or investigation. Preserve the agreed priority. The single-slice rule does not authorise a change to existing priorities.

- Set `spec.state` to `proposed`, `implementation.state` to `not-started` and `verification.state` to `undefined`.
- Set `specifiable.value` to `true` when specification work can start. Apply the [fixed values](#fixed-values) for an unapproved spec. Record the missing approval as the reason.
- Record `dependsOn`, `tier`, `placeholders` and `evidence.specs`. Set `governingContext` to `pending` and `nextAction` to `prepare`.
- Record the expected paths in `plannedFiles`. Use `[]` if the paths are unknown.
- Keep `parallelAllowed` false until the user authorises concurrent execution and the paths meet [Z6](ZAFIR-PROFILE.md#z6--concurrent-execution).

In one dated note, record the recommended order, reasons, lanes and applicable project authorisation. Include the user decision or the basis for the [single-slice rule](PLANNING.md#single-slice-rule).

### Steps 5.2 and 5.4 — Preparation

At Step 5.2, check the sources. Resolve `governingContext` and record the references by the [applicable deadline](ZAFIR-PROFILE.md#governing-context-assessment). If a required source is missing, mark the assessment as `blocked`. If a gap prevents specification, mark the spec as `blocked`.

Apply the [refinement checks](PREPARATION.md#52-refine-and-stress-test-the-slice). For an investigation, do not set `spec.state` to `blocked` or `specifiable.value` to `false` solely because the answer is unknown.

After [Markdown approval](SPEC-LAYOUT.md#slice-approval), record the Phase 1 changes.

1. Set `spec.state` to `approved`. Record the approval date in `spec.decidedOn`. For a slice, list the agreed interfaces in `seams`. Do not repeat the list in `spec.qualifier`.
2. Set `verification.state` to `defined`. Record the commands in `verification.commands`. In `verification.tests`, list scenario names for implementation slices or the planned tests for each [investigation criterion](SLICE-DISCIPLINE.md#investigations).
3. Set `specifiable.value` to `false`. Recompute implementation readiness. When ready, set `nextAction` to `investigate (5.5)` for investigations or `plan (5.5)` for implementation slices.

Commit the approved spec and register updates together in [Phase 1](PREPARATION.md#phase-1-commit). On resumption, verify the existing approval and commit before creating any new commit.

### Step 5.5 — Implementation

In the first Phase 2 commit, record the Phase 1 commit ID in `base` and `evidence.commits` for new work. Preserve [earlier combined commits](MIGRATION.md#earlier-combined-commits).

For an investigation, set `nextAction` to the next check or decision. Link to the spec that records the findings in `evidence.specs`.

For an implementation slice, set `nextAction` to the next stage of Step 5.5. Update it when the stage changes. Keep it unchanged during individual green steps.

Update `placeholders` when they change. Add derived scenarios to `verification.tests`.

For a pre-authorised amendment, record the class, paths, change and reviewer confirmation in a dated note.

### Blockers and decisions

Record each blocker in the affected object's `qualifier`. Specify the action to remove it in `nextAction`.

If implementation is blocked, set `implementation.state` to `blocked`. Apply the [fixed values](#fixed-values) for a failed implementation requirement.

For each override, deferral or decision, update the affected row and include the [decision note](#decision-notes) in the same commit.

For a standalone refactor, follow [Refactor record](SHORT-PATHS.md#refactor-record). For a trivial change, follow [Confirm and commit](SHORT-PATHS.md#bug-fix-workflow).

### Verification, review and integration

At Step 5.6, record `verification.state` as `passed` only after all applicable checks pass. Record the commands in `evidence.tests`. Include `evidence.browser` when a browser check ran.

At Step 5.7, record the reviewer and date in `evidence.reviews`.

| Procedure | Sequence |
|---|---|
| Normal | Step 5.6, Step 5.7, Phase 3, integration |
| Merge queue | Step 5.7, Step 5.6 on the combined tree, integration, Phase 3 |

In Phase 3, record `done` when the applicable completion conditions hold. Recompute readiness for dependents. A work branch result remains provisional.

At integration, merge rows by `id` and include new notes. Preserve the authoritative scheduling fields. Record the combined-tree gate evidence and the applicable update review. For a batch, use the [batch resolution review](CONCURRENCY.md#batches).

When Phase 3 follows integration, complete Phase 3 before recording `done` in the authoritative register.

Recompute readiness after integration and after any subsequent completion update. Release dependents only when the authoritative register confirms completion.

For registers without Z7, follow [Registers without Z7](MIGRATION.md#registers-without-z7) to record phase commit IDs.

### Step 6 — Feature closure

Apply Z4 and Z5. Verify that each slice and investigation is authoritatively `done` or `won't-do`. Confirm that each placeholder has a completed replacement or a recorded retention decision.

Check each integration commit ID against Git history for the applicable slice. Record these IDs in `evidence.commits`. A work branch commit alone does not prove integration. In `evidence.tests`, identify the commands run, results, verified revision and source. Use [evidence references](REGISTER-SCHEMA.md#evidence-references) to avoid copying logs.

- For [reused evidence](STANDING-RULES.md#verification-at-feature-closure), cite the original run and explain why it still covers the closing tree.
- Identify checks run at closure separately, including document validators.

In the proposed register, apply the [terminal state rules](#terminal-states). Set `verification.state` to `passed` and `implementation.state` to `done`. Include the `feature closed` note and [required metrics](IMPLEMENTATION.md#step-6--close-the-feature). Validate the proposed register before publishing it. Publish only after all closing checks pass.

### Terminal states

Apply the [fixed values](#fixed-values) for terminal states.

For `won't-do`, record the decision or successor.

## Reading the register

At Step 0, use this sequence.

1. Read `schemaVersion` and the [compatibility profile](MIGRATION.md#compatibility-profiles). Apply the declared mappings. Report an undeclared earlier or custom version before writing. Never migrate automatically. Obtain user approval before migrating or adding fields to a legacy register.
2. Read unfinished features, candidate slices, investigations, blocked items and their next actions in the authoritative register.
3. Check the execution system, including branches, worktrees and the integrator. Then read the applicable provisional registers.
4. Confirm ownership before assigning work. If ownership is uncertain, do not assign another worker. Neither `base` nor `implementable` proves activity.

During Stage 3 of Step 5.5, locate the last `Phase: 2` commit on the slice branch. Run the test battery there. Use the implementation plan, RED log and subsequent evidence to find the first incomplete task in plan order. Check for failing tests and missing [causal proof](IMPLEMENTATION.md#stage-3--turn-the-tests-green-one-at-a-time), including tests that passed before implementation. Preserve valid proofs. If all tasks are complete, look for the refactoring commit or the no-change result in the plan or slice evidence. If you cannot verify the check for the current changes, repeat it. Otherwise, resume at the next incomplete action.

The following examples use the current Zafir profile. Adapt paths and field names to the project's declared mappings. Candidate queries do not authorise admission.

```bash
R=docs/specs/STATUS.json
# Ready to implement
jq -r '.table[] | select(.implementable.value == true) | [.id, .name] | @tsv' "$R"
# Blocked items and next actions
jq -r '.table[] | select(.spec.state == "blocked" or .implementation.state == "blocked"
  or any(.assessments[]?; .state == "blocked")) | [.id, .nextAction] | @tsv' "$R"
# Candidate slices and investigations
jq -r '.table[] | select((.kind == "slice" or .kind == "investigation")
  and .implementation.state != "done" and .implementation.state != "won\u0027t-do"
  and (.base != null or .implementable.value == true))
  | [.feature, .id, .spec.state, .nextAction] | @tsv' "$R"
# Pending architecture change (Z2)
jq -r '.table[] | select(.kind == "feature" and .architecture.state == "pending-change") | .id' "$R"
# Active placeholders introduced by the selected feature
jq -r --arg feature invoicing '
  [.table[] | select(.feature == $feature) | .placeholders.introduces[]?.name]
  - [.table[] | select(.implementation.state == "done") | .placeholders.replaces[]?]
  - [.table[].placeholders.kept[]?.name] | .[]' "$R"
# Notes for one item
jq -r '.notes[] | select((.items // .slices // []) | index("invoicing-03")) | [.date, .title] | @tsv' "$R"
```
