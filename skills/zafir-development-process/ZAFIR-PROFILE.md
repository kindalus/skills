# Zafir profile

[Status register schema](REGISTER-SCHEMA.md) · [Register options](REGISTER-OPTIONS.md)

## Rows

### Purpose

The Zafir profile extends the generic register schema with requirements specific to the Zafir development process.

Each row must satisfy the [Row contract](REGISTER-SCHEMA.md#row-contract) and the applicable Zafir requirements.

### Work item types

The Zafir profile defines three work item types.

| Property | Feature | Slice | Investigation |
|---|---|---|---|
| `kind` | `feature` | `slice` | `investigation` |
| `id` | `<feature-slug>` | `<feature-slug>-NN` | `<feature-slug>-NN` |
| `feature` | Not applicable | Required | Required |
| `tier` | Not applicable | Required | Required |
| `dependsOn` | Empty array | Actual dependencies | Actual dependencies |
| `implementable.value` | Always `false` | Derived | Derived |

### Feature rows

A feature row represents a feature throughout its life.

Apply the following rules:

- Use the feature slug as the identifier.
- Use `brainstorm.md` as the feature specification.
- Set `dependsOn` to an empty array.
- Set `implementable.value` to `false`.
- Set `implementable.reason` to `"features close in Step 6"`.

Close the feature according to [Step 6](IMPLEMENTATION.md#step-6--close-the-feature).

### Slice rows

A slice row represents one implementation slice.

Record:

- The identifier of the owning feature.
- The applicable tier.
- The actual dependencies.
- The applicable Zafir extension fields.

Use the slice specification as the source of the approved scope.

### Investigation rows

An investigation row represents a time-limited investigation.

An investigation produces a decision, a contract or a measured fact.

Apply the slice identification and dependency rules.

Set `kind` to `investigation`.

Follow the [investigation procedure](SLICE-DISCIPLINE.md#investigations). Apply [Z3](#z3--completion-requirements) to the investigation.

### Identifiers and dependencies

Slices and investigations share the numbering sequence of their owning feature.

Example:

```text
invoicing
 |
 +-- invoicing-01    slice
 +-- invoicing-02    investigation
 +-- invoicing-03    slice
```

Follow [Slice numbering](SPEC-LAYOUT.md#slice-numbering).

Record actual dependencies, including required decisions, investigation results and approved execution constraints.

Do not include the owning feature in `dependsOn`.

Do not create dependencies solely to represent execution priority.

## Zafir extension fields

### Purpose

The Zafir extension fields record information required by the Zafir development process.

The applicable work item type and process phase determine which fields are required.

### Field requirements

| Field | Applies to | Purpose |
|---|---|---|
| `kind` | All rows | Identify the work item type. |
| `feature` | Slices and investigations | Identify the owning feature. |
| `tier` | Slices and investigations | Identify the ordering group. |
| `design` | Features | Record the feature design state. |
| `architecture` | Features | Record the architecture state. |
| `base` | Slices and investigations | Identify the starting revision of the work branch. |
| `parallelAllowed` | Slices and investigations | Record permission for concurrent admission. |
| `plannedFiles` | Slices and investigations | Record the expected file paths. |
| `seams` | Slices | Record the interfaces agreed at Step 5.4. |
| `placeholders` | Slices and investigations | Record the use and replacement of placeholders. |

The permitted `tier` values are:

- `business`
- `security`
- `infrastructure`

### Architecture and design

Use the following state values.

| Field | Permitted values |
|---|---|
| `design.state` | `proposed`, `approved`, `deferred` |
| `architecture.state` | `not-yet-created`, `consistent`, `pending-change`, `changed-and-approved` |

Record the applicable decision date in `decidedOn`.

Follow [Architecture vs feature design](SPEC-LAYOUT.md#architecture-vs-feature-design).

### Base revision

Record `base` in the first Phase 2 commit.

For new work, use the Phase 1 commit ID. For [earlier combined commits](MIGRATION.md#earlier-combined-commits), preserve the original base.

Do not record `base` before the applicable revision exists.

When Rule Z7 applies, also record `base` in `evidence.commits`.

### Concurrency and planned files

Set `parallelAllowed` to `false` by default.

Record the expected repository-relative file paths in `plannedFiles`.

Use an empty array when the paths are unknown.

```json
{
  "parallelAllowed": false,
  "plannedFiles": []
}
```

When the paths become known:

1. Update `plannedFiles`.
2. Verify that the paths satisfy Rule Z6.
3. Check the applicable concurrency authorisation.
4. Set `parallelAllowed` to `true` if the applicable requirements are satisfied.

Do not request an existing authorisation again.

Permission for concurrent admission does not guarantee admission.

### Components and contexts

Declare the permitted values of `components` and `contexts` at the first execution of Step 4.

For `components`, use the applicable module map and the following standard values:

- `api`
- `ui`
- `database`
- `tests`
- `docs`

For `contexts`, use the values defined in `CONTEXT-MAP.md`.

If the project has a single context, use the project context.

Adding a component or context value requires a minor schema version change.

### Governing context assessment

Every Zafir work item requires the `governingContext` assessment.

Set its initial state to `pending`.

Do not use `not-required` for this assessment.

Apply the following resolution requirements.

| Work item | Resolution deadline |
|---|---|
| Feature | Step 2, before brainstorm approval. |
| Local slice | Step 5.2. |
| Transversal slice | Step 5.2. |
| Lite slice | No later than Step 5.4, before approval. |

To resolve the assessment:

1. Identify the applicable requirements and constraints.
2. Consult the applicable sources.
3. Verify that the specification satisfies those requirements.
4. Record the applicable obligations, exclusions and verification requirements.
5. Record references to the supporting sources.
6. Set the assessment state to `resolved`.

If a required source is missing, set the assessment state to `blocked`.

Identify the blocker and follow [Missing information](GOVERNING-CONTEXT.md#missing-information).

Add other assessments when the governing context requires them.

### Placeholders

Use the following structure.

```json
{
  "reuses": [],
  "introduces": [],
  "replaces": [],
  "kept": []
}
```

| Field | Contents |
|---|---|
| `reuses` | Names of existing implementations used without replacement. |
| `introduces` | Placeholders introduced by the work item. |
| `replaces` | Names of placeholders removed by the work item. |
| `kept` | Placeholders retained by recorded decision. |

Each entry in `introduces` contains:

| Field | Purpose |
|---|---|
| `name` | Identify the placeholder. |
| `standsInFor` | Identify the dependency it represents. |
| `livesAt` | Identify its location. |
| `security` | Indicate whether it performs a security function. |
| `replacedBy` | Identify the work item responsible for its replacement. |

Report a missing `replacedBy` as a finding.

Each entry in `kept` contains the placeholder name and the applicable decision.

Determine the placeholder status from the recorded information.

| Status | Condition |
|---|---|
| Active | Introduced, with no completed replacement and no recorded decision to retain it. |
| Replaced | A completed work item has replaced it. |
| Kept | A recorded decision permits its retention. |

Do not store the derived status in a separate field.

Follow [Contracts and placeholders](SLICE-DISCIPLINE.md#contracts-and-placeholders).

## Rules Z1–Z7

### Purpose

These rules define the additional requirements of the Zafir profile.

Apply them together with the [Invariants](REGISTER-SCHEMA.md#invariants).

### Z1 — Priority and dependencies

The order of rows in `table` represents the approved default execution priority.

Apply the following rules:

- Without concurrent execution, start only the next unfinished slice of the applicable feature.
- With concurrent execution, apply the admission requirements.
- Wait for each actual dependency to be authoritatively `done`.
- Do not create artificial predecessor or join dependencies.
- Remove a dependency only when supporting evidence exists and the user approves the revised plan.

Execution priority does not create a dependency.

### Z2 — Pending architecture changes

Only one feature at a time can have `architecture.state` set to `pending-change`.

The same feature can contain multiple related architecture changes pending approval.

Follow [Pending architecture changes](SPEC-LAYOUT.md#pending-architecture-changes).

### Z3 — Completion requirements

Before a slice can be authoritatively `done`, verify that:

- `base` identifies the applicable starting revision.
- `verification.state` is `passed`.
- The required reviews are recorded.
- All required phase commits exist.
- The slice is integrated.
- The combined-tree verification evidence is recorded.
- The authoritative register contains the required completion evidence.

Accept the commit combinations explicitly permitted by the applicable procedure.

Do not require separate commits for phases that were validly combined.

The completing commit provides its own evidence through the Git history.

When Phase 3 follows integration, complete Phase 3 before confirming completion.

A provisional `done` state does not release dependent work.

Follow [Integration and completion](STANDING-RULES.md#integration-and-completion).

### Z4 — Security placeholders

At feature closure, each remaining security placeholder must have a recorded decision that permits its retention.

Record that decision in `placeholders.kept`.

A deployable build can contain a security placeholder only when:

- The user explicitly authorises it.
- The build contains test data only.

Never use a security placeholder with real data in a deployable build.

A user decision cannot override this restriction.

### Z5 — Feature closure

A feature can be marked as `done` only when:

- All its slices and investigations are authoritatively `done` or `won't-do`.
- Each introduced placeholder has been replaced or retained by recorded decision.
- All applicable Step 6 requirements are satisfied.

An active placeholder prevents feature closure.

Apply Rule Z4 to every retained security placeholder.

### Z6 — Concurrent execution

Set `parallelAllowed` to `true` only when both requirements are satisfied.

1. The user has authorised concurrent execution for the work item or through an applicable project decision.
2. `plannedFiles` contains a non-empty list of unique, normalised repository-relative file paths without glob patterns.

Reference the applicable project authorisation in the Step 4 note.

Overlapping file paths do not automatically prevent concurrent execution.

Different file paths do not establish independence.

Apply the [Admission](CONCURRENCY.md#admission) requirements before execution.

### Z7 — Commit evidence

Use the Git history as the source of slice phase commit evidence.

Each slice commit must contain the applicable trailers.

```text
Slice: <id>
Phase: <phase>
```

The permitted phase values are `1`, `2`, `3` and `integration`.

Record `base` in `evidence.commits`.

Use the following command to locate the applicable phase commits.

```bash
git log --grep "^Slice: <id>$"
```

Verify that the required phases are represented, including any permitted commit combinations.

Do not append phase commit identifiers to the register after the commit.

Apply the Step 6 evidence requirements to feature rows.

The register template uses schema version `3.1.0` and includes Rule Z7.

A register at version `3.0.0` can adopt Z7 through a recorded project decision.

Follow [Opting into 3.1.0](MIGRATION.md#opting-into-310).

Until adoption, follow [Registers without Z7](MIGRATION.md#registers-without-z7).
