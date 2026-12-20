# Migration and process revisions

Use [Terms](TERMS.md#terms) for process vocabulary. Choose the procedure for the work you need to perform.

| Task | Procedure |
|---|---|
| Adopt a process revision | Read the dated entries below and check the [process version](SKILL.md#process-version). |
| Migrate an earlier Zafir register | [Register v1/v2 → v3](#register-v1v2--v3) |
| Adopt an optional capability | [Opting into 3.1.0](#opting-into-310) |
| Record phase evidence without Z7 | [Registers without Z7](#registers-without-z7) |
| Use an earlier or custom register | [Compatibility profiles](#compatibility-profiles) |
| Locate a former section | [Moved sections](#moved-sections) |

A process revision does not require a register migration. If a slice has started Step 5.5, finish it under the process version it started with. Record that version in a dated note in the slice spec.

Propose each migration to the user. Explain the target version, affected data, options and compatibility impact. Obtain approval and record the decision in a dated note. Never migrate automatically.

Each dated section describes a revision and its adoption instructions. Use the current procedures linked below for new work. Preserve previous approvals, decisions and evidence.

### Earlier combined commits

For new work, keep [Phase 1](SPEC-LAYOUT.md#phase-1--preparation) separate from Phase 2 in both project profiles. If Step 5.5 already started, follow the procedure in force when it started.

For a valid earlier Lite commit that combined Phase 1 with the first Phase 2 commit, preserve its `Phase: 2` trailer and use its parent as `base`. Check the approval, register and commit contents under the original rules. Do not split the commit, repeat the approval or rewrite history. If the evidence is incomplete, follow the [resume procedure](SKILL.md#04-determine-the-resume-point).

## Process revision 2026-12-20

Apply this revision to new work. Keep the original process version for slices that have started Step 5.5. No register migration is required.

- Check the [single-slice rule](PLANNING.md#single-slice-rule) before requesting plan agreement. Keep explicit approval of the slice specification.
- Reuse valid evidence for [verification](STANDING-RULES.md#reuse-of-verification-evidence) and [review](IMPLEMENTATION.md#57-review-before-done). Check the scope of each correction.
- Follow the [integration queue](CONCURRENCY.md#integration-queue) when a candidate or the integration branch changes. Confirm integration in Git before [feature closure](IMPLEMENTATION.md#step-6--close-the-feature).

### Skill maintenance roadmap — Phase 4 deferred

Phase 4 of the skill review is on hold until maintainers have tested version 2026-12-20 as published on real work. This roadmap adds no steps to feature delivery.

After the trial, compare Lite, Local and Transversal work with similar past changes. Use existing records to assess decision delays, repeated checks, corrections after review and the effort to resume work.

Use the findings to decide whether to reduce paperwork for Lite features, narrow the required reading, consolidate duplicate rules or automate mechanical checks. Preserve the quality controls that prevented errors.

## Process revision 2026-12-19.2

Apply this second revision of 2026-12-19 to new work. Keep the original process version for slices that have started Step 5.5. No register migration is required.

- [Trace the impact](CLASSIFICATION.md#trace-the-impact) on consumers and dependencies. Select the lane by impact and risk in both project profiles.
- Reuse verified approvals for unchanged content. In lite projects, check when the [architecture commit can include the default design deferral](PLANNING.md#default-deferral-in-the-architecture-commit).
- Publish Phase 1 before execution. Preserve [earlier combined commits](#earlier-combined-commits).
- Record each decision once. Check the [decision notes](STATUS-REGISTER.md#decision-notes) when you resume work.
- Reuse integration evidence at closure only when all [verification conditions](STANDING-RULES.md#verification-at-feature-closure) hold.

## Process revision 2026-12-19

Keep the process version of each slice that has started Step 5.5. Apply this revision to new work.

- Start at [Step 0](SKILL.md#step-0--apply-this-skill). Use the [procedure index](SKILL.md#procedures-and-references) to locate the applicable rules.
- Check the governing context before approval. Require independent implementation review for concurrent work, including Lite slices.
- Keep the existing register schema and compatibility mappings. Use [register validation](STATUS-REGISTER.md#safe-update-procedure-for-a-skill) with `--current` only when the current rules apply.
- When merging register rows, you can use `--protect-register` to preserve scheduling fields and existing evidence. Reconcile notes and recompute readiness separately.
- For requested [slice presentations](SPEC-LAYOUT.md#html-presentations), use the full source hash in new file names. Preserve previous presentations.

## Process revision 2026-10-24

| Historical change | Application at adoption |
|---|---|
| Stage 3 of Step 5.5 added the `ponytail` refactoring check after all slice tests passed. | Apply to slices starting implementation after adoption. Complete the check before verification and review. |
| [Tool discipline](STANDING-RULES.md#tool-discipline) specified JSON access by ID with `jq` or Python, scripted merges, tool-generated hashes and bounded reads. | Apply by default. Examples include `scripts/json_get.py` for reads and `scripts/json_merge_by_id.py` for merges. Use graft or `rg -n` with line ranges for Markdown and code. Limit shell output to about 40 lines. |
| [User communication](STANDING-RULES.md#talking-to-the-user) specified concise messages, tables where useful and the `unslop` checks. | Apply by default. |
| [Ports for I/O](ARCHITECTURE-GUIDELINE.md#ports-for-every-io-operation) became a recommendation at Step 3.1 and a preference at Step 5.5. | Apply at the next recommendation or slice. Do not rework existing code solely to add ports. |

For the current [refactoring procedure](SPEC-LAYOUT.md#refactoring), commit changes separately in Phase 2. If nothing changes, record the result in the plan without an empty commit.

## Process revision 2026-10-21

| Historical change | Application at adoption |
|---|---|
| Each slice from Phase 2, bug fix, trivial change and R-lane change used a separate branch and a `--no-ff` merge. The sequential shortcut omitted update steps. | Apply from the next slice or fix. Preserve work already committed on the integration branch. |
| Lite projects approved slice Markdown without HTML and used all three stages of Step 5.5. | Apply from the next Lite approval. Preserve previous HTML approval records. |
| Feature closure recorded integration commits and test evidence under I8 and I9. | Apply to new closures. Do not reopen closed features. |
| Step 0 identified the marker commits authorised by invoking the development process. | Apply by default. [Reviewing the skill](STANDING-RULES.md#commit-authorisation) does not authorise commits. |
| The revision added `assets/STATUS.template.json` and `scripts/validate_register.py`. The `reuses` and `replaces` arrays contained placeholder names. | Use the template for new registers. Existing v3 registers could be checked without migration. |
| The revision added [Terms](TERMS.md#terms), renamed cycles as stages and green steps, and consolidated [moved sections](#moved-sections) and [commit rules](STANDING-RULES.md#commits-are-the-markers). | No project action. |
| The `3.1.0` template enabled Z7 by default. | Existing `3.0.0` registers could adopt Z7 by recorded decision. Until adoption, use [Registers without Z7](#registers-without-z7). |
| Slice presentations used the project's deterministic renderer. Other presentations used `html-slide-deck`. | Apply from the next slice approval. Preserve previously approved presentations. |
| The validator required `governingContext` on each row and reported malformed fields. | For affected registers, the revision called for adding the assessment in the next authorised commit. Use `pending` or `resolved` with supporting references as applicable. |
| The validator required `decidedOn` for approved specs and `tests` and `commands` for defined verification and passed slice verification. It warned about missing blocker qualifiers. | The revision called for restoring missing data from the spec and approval record in the next authorised commit. |
| The integrator created Phase 1 commits on the integration branch. | Apply by default. Preserve previous approval commits. |
| The reference renderer was `scripts/render_slice_deck.py`. | Adopt it at the first slice approval if the project has no compatible renderer. |
| Lite projects could combine Phase 1 with the first Phase 2 commit and Phase 3 with the last green step. | For the first combination, follow [Earlier combined commits](#earlier-combined-commits). For the final combination, apply the [Lite rules](SPEC-LAYOUT.md#combine-phase-3-with-the-last-green-step). |
| The revision defined independent reviewers, including eligible fresh agent sessions. | Apply the [reviewer eligibility rules](ROLES.md#review-independence) by default. |
| Green steps stopped updating `nextAction` individually. | For slices starting implementation after adoption, use the plan and branch to [resume Stage 3 of Step 5.5](STATUS-REGISTER.md#reading-the-register). |

For current work, apply the [HTML presentation rules](SPEC-LAYOUT.md#html-presentations), [Lite exceptions](SHORT-PATHS.md#optional-commit-combinations) and [integration procedure](CONCURRENCY.md#integration-queue). Check the declared schema and profile before changing existing rows.

## Process revision 2026-10-14

| Historical change | Application at adoption |
|---|---|
| Step 5.5 introduced the plan, optional contract skeleton and test plumbing, complete test battery, RED log and incremental green steps. | Apply to slices starting implementation after adoption. |
| Integration added batches, gate timing rules and a documentation-only Phase 3 with document validators after the integration gate. | Apply at the next integration. Equivalent local batch or gate rules could refer to this procedure. |
| M1 included constructors. M3 covered migration renumbering. Projects could define standing classes. | Apply by default. The revision allowed projects to disable these classes by recorded decision. |
| The revision introduced integration metrics, optional task reviews, roles and process version tracking. | Apply at the next integration. Task reviews require a project decision. |

This revision did not change the register. For current work, follow [Implementation](IMPLEMENTATION.md) and [Batches](CONCURRENCY.md#batches).

## Process revision 2026-10-01

| Historical change | Application at adoption |
|---|---|
| The integration queue replaced the file-disjoint parallel exception. | Follow the adoption instructions below. |
| Branches were updated by merge. | The revision called for changing local rebase rules or recording the loss of evidence from phase identifiers and `base`. |
| Risk lanes (R, local, transversal) introduced proportional preparation, impact maps, feasibility checks, delivery packages and pre-mortems. | Classify new slices at the next Step 4 or 5.1. Preserve approved specs. |
| The revision introduced mechanical amendment classes, one decision round per preparation, admission, execution and integration, and just-in-time preparation with a freshness check. | Apply by default. The revision allowed exceptions by recorded project decision. |
| The revision required one causal proof per fact, guard integrity, independent review, Git metrics and versioned evidence. | Apply from the next slice. |
| Slice commits gained `Slice:` and `Phase:` trailers. | Apply from the next commit, subject to the repository's commit format rules. |

For sequential work, this revision required no concurrency changes. To adopt concurrent execution, projects recorded the decision and updated the Z6 description in `rules` with a dated note. Compatibility profiles without Z6 recorded only the decision.

Existing `plannedFiles` remained forecasts. Stricter policies and previous local decisions remained valid. Projects could replace equivalent local rules with references.

The revision retained `schemaVersion 3.0.0` and supported existing v3 registers and declared compatibility profiles.

For current work, [preserve commit history](STANDING-RULES.md#preservation-of-commit-history). Recording evidence loss does not permit a rebase. Use [Request classification](CLASSIFICATION.md#request-classification) for Refactor and [Admission](CONCURRENCY.md#admission) for concurrent execution.

## Register v1/v2 → v3

Use this procedure only for an approved migration of a v1 or v2 Zafir register. A declared compatibility profile remains a valid alternative.

### Check compatibility before migration

Compare the source requirements with the proposed target requirements. Apply [Schema version changes](REGISTER-SCHEMA.md#schema-version-changes).

- Correct a validator that accepts data already prohibited by the applicable contract. Preserve registers that meet that contract.
- If a new requirement invalidates a previously valid register, introduce a new major schema version. Do not enforce that requirement retroactively.
- Do not change the version of an existing register without an approved migration. For newer or custom schemas, inspect the applicable policy. Never downgrade a register.

The table describes the reviewed requirements. Enforce each requirement only where the applicable contract supports it. Check these [invariants](REGISTER-SCHEMA.md#invariants) against the declared source rules and the proposed target rules.

| Rule | Target requirement | Migration check |
|---|---|---|
| I7 | Both readiness values are false for `done` and `won't-do`. | Check both values in both terminal states. An earlier rule may have covered only `implementable` for `done`. |
| I10 | Each blocked object records its own blocker in `qualifier`. | Earlier rules allowed a blocker in `reason` or `nextAction`. Identify the affected object before changing any field. |
| I11 | Record the decision or successor for `won't-do`. | Verify the actual decision or successor. A note that only names the row is insufficient evidence. |
| I12 | Each negative readiness result has a specific reason. | Check the meaning of existing reasons. Do not invent an explanation. |
| I14 | Each date is a valid calendar date in `YYYY-MM-DD` format. | Check which formats the source permitted. Preserve original values until the user approves conversion. |

If required evidence is missing, report the affected IDs and the missing information. Never infer an approval or decision.

### Prepare and verify a candidate

1. Pause register writers. Keep a recoverable copy. Inspect the source version, custom columns, rules, validators and consumers. Prepare incompatible consumers for the target format first.
2. Use a JSON library and the [safe update procedure](STATUS-REGISTER.md#safe-update-procedure-for-a-skill). Work on a candidate copy. Preserve IDs, row order, states, qualifiers, dates, evidence, notes and unrelated extensions.
3. Set `parallelAllowed` to `false` on every slice and investigation. Preserve `plannedFiles` or use `[]` when absent. A previous pair approval does not authorise other combinations.
4. Preserve each dependency initially. Remove an artificial predecessor or join dependency only when approved specs prove it unnecessary. Obtain approval for the revised plan and record each removal and its reason. Refer uncertain dependencies to the user.
5. Copy the previous `parallelWith` values into a dated note before removing the field. Declare `parallelAllowed` and `plannedFiles`.
6. For the standard migration, propose version `3.1.0` with Z7. If approved, set `schemaVersion` to `3.1.0` and declare Z1–Z7 alongside I1–I16. If the user declines Z7, revise the proposal before proceeding. Preserve compatible project rules. Do not change historical approvals, completed work or recorded commit IDs.
7. Recompute readiness. Validate the candidate against the approved version, profile and declared options. Report changed IDs and blockers.
8. If validation fails, publish nothing and keep writers paused. Otherwise, include the verified migration in the next authorised phase commit. Resume writers against the verified register.

## Opting into 3.1.0

Version `3.1.0` supports three independent [options](REGISTER-OPTIONS.md#opt-in-options-schema-310). The declarations determine which options are active.

| Option | Declaration | Effect |
|---|---|---|
| `areas` | `columns` | Extend the envelope forecast with directories. |
| Z7 | `rules` | Use commit trailers to locate phase evidence. |
| Z8 | `rules` | Generate one logical register from partitioned source files. |

Adopt one option at a time. Obtain user approval and record the decision. Declare the option and update the version if necessary. Update the applicable validators and consumers in the same commit. Validate the result.

**Z7.** Preserve the phase commit IDs already in `evidence.commits`. They remain evidence for earlier commits with or without trailers. Apply [Z7](ZAFIR-PROFILE.md#z7--commit-evidence) to subsequent commits.

**Z8.** Before switching writers:

1. Keep the original register as the recovery copy.
2. Prepare a separate reference register from the original. Apply only the approved migration changes, including the Z8 declaration and dated note.
3. Declare the source locations and aggregation script. Generate the aggregate from the partitioned sources.
4. Compare the aggregate with the reference register byte for byte or field for field. Preserve row and note order. Check project-wide notes and notes that reference multiple items. Do not duplicate notes.
5. If the comparison or validation fails, keep the original register authoritative. Report the differences. Do not switch writers.
6. After verification, direct writers to the source files. Regenerate the aggregate after each update. Use it for queries and validation. Never edit it directly.

Follow [Partitioned storage](REGISTER-OPTIONS.md#partitioned-storage-z8) for the complete aggregation requirements.

## Registers without Z7

Check `rules` for Z7. A `3.1.0` register can use `areas` or Z8 without Z7. For a compatibility profile, use its declared evidence mappings.

When Z7 is absent, use `evidence.commits` for phase evidence. A commit cannot contain its own identifier.

1. At each register update, append the outstanding phase commit IDs for the applicable rows.
2. During Phase 2, include the previous Phase 2 commit ID at the next register update.
3. After Phase 3 or integration, append the corresponding ID at the next commit that updates the register.

For [Z3](ZAFIR-PROFILE.md#z3--completion-requirements), check earlier phase commits against the recorded IDs. Use Git history for the completing commit until the next register update.

Adoption of [Z7](#opting-into-310) is recommended and requires a recorded decision.

## Compatibility profiles

An earlier or custom register can remain in use indefinitely under a declared compatibility profile. At [Step 0](STATUS-REGISTER.md#reading-the-register), check `summary`, the register rules and the repository instruction that specifies the register location for the profile declaration.

Apply the safe update procedure, readiness gates, invariants and transitions through the declared mappings. Write only declared fields. Use the register's own vocabulary. Obtain approval before adding columns, changing `schemaVersion` or normalising values.

A v1 register may use `table` without Zafir extension fields. Locate the required information in the mapped sources.

| Missing field | Source |
|---|---|
| `parallelAllowed` | Recorded project concurrency decision |
| `plannedFiles` and `areas` | Slice spec or project envelope file |
| `base` and phase identifiers | Spec, `evidence.commits` or commit trailers, as applicable |
| `seams`, `placeholders` and lane | Slice spec |
| `kind` and `feature` | Item ID and spec path |

Apply the relevant Zafir rules to these sources. Do not assume that an absent option has been adopted.

| Earlier representation | Interpretation | Optional migration target |
|---|---|---|
| Free-text policy field | Resolve the assessment only if the text records obligations, exclusions and tests. | Preserve the text in `assessments.<name>.summary` if declared. Record the applicable state. |
| Tests in `evidence` | Use the readiness rule to identify planned checks. Use execution records as proof of actual runs. | `verification` for planned checks and `evidence.tests` for execution evidence |
| `notes[].slices` | Work items referenced by the note | `notes[].items` or `slices` declared in `noteColumns` |
| Single `status` | Interpret the specification and implementation states according to the register rules. | Separate `spec`, `implementation` and readiness fields |
| Implicit state vocabularies | Consult the register rules and existing rows. | Explicit enumerations and a validator |
| Component aliases | Preserve the recorded names. | Declared vocabulary with an approved one-time alias migration |

Preserve the source text, qualifiers, notes and evidence when transferring information to new fields.

## Moved sections

Use this table to locate earlier references. Historical names remain valid for lookup.

| Former section | Now |
| --- | --- |
| REGISTER-SCHEMA *Zafir profile* | [ZAFIR-PROFILE.md](ZAFIR-PROFILE.md) |
| REGISTER-SCHEMA *Opt-in options (schema 3.1.0)* | [REGISTER-OPTIONS.md](REGISTER-OPTIONS.md) |
| SPEC-LAYOUT *Rows* | [Rows](ZAFIR-PROFILE.md#rows) (ZAFIR-PROFILE) |
| SPEC-LAYOUT *Zafir extension fields, declared in `columns`* | [Zafir extension fields](ZAFIR-PROFILE.md#zafir-extension-fields) and [Rules Z1–Z7](ZAFIR-PROFILE.md#rules-z1z7) (Z6 governs permission and envelope) |
| REGISTER-SCHEMA *Rules Z1–Z6*; *Opt-in options* › Z7 | [Rules Z1–Z7](ZAFIR-PROFILE.md#rules-z1z7) |
| SKILL.md *Precedence and exceptions* rule 7 (commits) | [Commits are the markers](STANDING-RULES.md#commits-are-the-markers) |
| SPEC-LAYOUT *Zafir register version and migration* | this file |
| SPEC-LAYOUT *Admission and readiness* | [Admission](CONCURRENCY.md#admission); [Readiness gates](REGISTER-SCHEMA.md#readiness-gates) |
| SPEC-LAYOUT *How the process writes the register*, *Reading the register* | [STATUS-REGISTER.md](STATUS-REGISTER.md), same titles |
| STATUS-REGISTER *Purpose* | [STATUS-REGISTER.md](STATUS-REGISTER.md) introduction |
| STATUS-REGISTER *Normative vocabulary*, *Readiness gates*, *Document contract*, *Row contract*, *Note contract*, *Invariants*, *State transitions*, *Evidence rules*, *Extension rules*, *Completion criterion* | [REGISTER-SCHEMA.md](REGISTER-SCHEMA.md), with *Completion criterion* now called [Register conformance](REGISTER-SCHEMA.md#register-conformance) |
| STATUS-REGISTER v1 compatibility table | [Compatibility profiles](#compatibility-profiles) |
| SLICE-DISCIPLINE *Parallel exception* (replaced 2026-10-01) | [CONCURRENCY.md](CONCURRENCY.md) |
| SLICE-DISCIPLINE *Eligibility and scheduling* | [Admission](CONCURRENCY.md#admission) |
| SLICE-DISCIPLINE *Scope changes and recovery* | [Scope changes](IMPLEMENTATION.md#scope-changes) |
| SLICE-DISCIPLINE *Single-writer integration* | [Integration queue](CONCURRENCY.md#integration-queue) |
| IMPLEMENTATION 5.1–5.4 | [PREPARATION.md](PREPARATION.md), same numbers |
| STATUS-REGISTER *first cycle*, *later cycles* rows | [Step 5.5 — Implementation](STATUS-REGISTER.md#step-55--implementation) |
| SHORT-PATHS *Behaviour-free refactor (R lane)* | [Behaviour-free refactor](SHORT-PATHS.md#behaviour-free-refactor) |
