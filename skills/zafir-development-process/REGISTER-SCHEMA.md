# Status register schema

## Purpose

This document defines the structure, permitted values and validity requirements of the status register.

The register provides information about:

- Existing work items.
- Dependencies between work items.
- Specification states.
- Implementation states.
- Assessments and verification.
- Readiness for specification and implementation.
- Evidence of decisions and completed work.

The generic schema is independent of the project domain.

The Zafir profile adds requirements specific to the Zafir development process.

## Applicability

Use the [index](#document-index) to read the sections for your task. Consult examples as needed.

When creating, updating, validating or extending a register, check all applicable [conformance requirements](#conformance-requirements).

Apply the schema version, register profile and options declared by the project.

Projects can use their own terminology for work items and define additional assessments.

Preserve the meaning of the applicable schema requirements.

See [Terms](TERMS.md#terms) for the process vocabulary.

## Related files

| File | Purpose |
|---|---|
| [ZAFIR-PROFILE.md](ZAFIR-PROFILE.md) | Apply the Zafir row requirements, extension fields and rules Z1–Z7. |
| [REGISTER-OPTIONS.md](REGISTER-OPTIONS.md) | Check which options apply and how to adopt them. |
| [STATUS.template.json](assets/STATUS.template.json) | Create a new status register. |
| [STATUS-REGISTER.md](STATUS-REGISTER.md) | Read and update the register. |
| [MIGRATION.md](MIGRATION.md) | Apply migration and compatibility rules. |
| [validate_register.py](scripts/validate_register.py) | Perform the supported automatic checks. |

The validator checks the register information that its implementation supports.

Additional verification can require manual inspection, project records or Git history.

## Document index

Use the following table to locate the applicable requirements.

| Task | Section |
|---|---|
| Identify permitted states | [Normative vocabulary](#normative-vocabulary) |
| Determine readiness | [Readiness gates](#readiness-gates) |
| Define the document structure | [Document contract](#document-contract) |
| Define a work item row | [Row contract](#row-contract) |
| Record a note | [Note contract](#note-contract) |
| Verify invariants | [Invariants](#invariants) |
| Change a state | [State transitions](#state-transitions) |
| Record evidence | [Evidence rules](#evidence-rules) |
| Extend the schema | [Extension rules](#extension-rules) |
| <a id="zafir-profile"></a>Apply the Zafir requirements | [Zafir profile](ZAFIR-PROFILE.md#zafir-profile) |
| <a id="rows"></a>Identify the work item type | [Rows](ZAFIR-PROFILE.md#rows) |
| <a id="zafir-extension-fields"></a>Check the fields for each work item type | [Zafir extension fields](ZAFIR-PROFILE.md#zafir-extension-fields) |
| <a id="rules-z1z7"></a>Verify the Zafir rules | [Rules Z1–Z7](ZAFIR-PROFILE.md#rules-z1z7) |
| <a id="opt-in-options-schema-310"></a>Adopt optional capabilities | [Opt-in options](REGISTER-OPTIONS.md#opt-in-options-schema-310) |
| Verify register conformance | [Register conformance](#register-conformance) |

## Normative vocabulary

### Purpose

This section defines the requirement levels and the permitted state values of the status register.

Use the exact spelling and case of each state value.

Each state field contains one value.

Do not combine state values.

### Requirement levels

The following terms define the obligations of the schema.

| Term | Meaning |
|---|---|
| `REQUIRED` | The element must be present or the rule must be satisfied. |
| `OPTIONAL` | The element may be present or the rule may be applied. |
| `FORBIDDEN` | The element must be absent or the action must not occur. |

These terms describe requirements. Do not use them as state values.

### Specification states

Use the following values for `spec.state`.

| Value | Meaning |
|---|---|
| `proposed` | The specification is a draft or its approval is incomplete. |
| `approved` | The user explicitly approved the specification. |
| `blocked` | A missing source, decision or dependency prevents the specification from progressing. |
| `n/a` | The applicable procedure does not require a separate specification. |

When `spec.state` is `approved`, record the approval date in `spec.decidedOn`.

### Implementation states

Use the following values for `implementation.state`.

| Value | Meaning |
|---|---|
| `not-started` | The implementation has no recorded blocker or terminal outcome. |
| `blocked` | An unresolved condition prevents the implementation from progressing. |
| `done` | The approved scope is implemented and verified. The required evidence is recorded. |
| `won't-do` | A decision was made not to implement or continue the work. The decision or successor is recorded. |

`done` and `won't-do` are terminal states.

The implementation state does not establish whether execution is currently active.

### Assessment states

Use the following values for `assessments.<name>.state`.

| Value | Meaning |
|---|---|
| `not-required` | The assessment does not apply. The reason is recorded. |
| `pending` | The assessment is incomplete. |
| `resolved` | The applicable obligations, exclusions and tests are recorded. |
| `blocked` | An unresolved condition prevents completion of the assessment. |

Apply the requirements of each assessment independently.

### Verification states

Use the following values for `verification.state`.

| Value | Meaning |
|---|---|
| `undefined` | The verification requirements are not yet defined. |
| `defined` | The required tests and commands are recorded. |
| `passed` | The required verification passed for the reported implementation. |
| `failed` | The required verification failed for the reported implementation. |

### State, readiness and activity

State, readiness and activity answer different questions.

| Information | Question | Source |
|---|---|---|
| State | What is the recorded condition of the work item? | Applicable `state` field |
| Specification readiness | Can specification work start now? | `specifiable.value` |
| Implementation readiness | Can implementation work start now? | `implementable.value` |
| Activity | Is someone currently working on the item? | External execution system |

Do not use `ready` or `in-progress` as state values.

Do not infer execution activity from the implementation state or readiness fields.

For example, an item can have `implementation.state = not-started` while an agent is implementing it.

Follow [Readiness gates](#readiness-gates) to determine readiness.

### Qualifiers, reasons and dates

Use each field only where the schema permits it.

| Field | Purpose |
|---|---|
| `state` | Record the current state. |
| `qualifier` | Explain or clarify the recorded state. |
| `reason` | Explain the readiness result. |
| `decidedOn` | Record the date of the applicable decision. |

Apply the following rules.

- Do not use `qualifier` to encode an additional state.
- Record a specific reason when `specifiable.value` is `false`.
- Record a specific reason when `implementable.value` is `false`.
- Use the `YYYY-MM-DD` format for decision dates.

### Vocabulary changes

Do not introduce a new state value without changing the schema version and defining the applicable migration rules.

Follow [Extension rules](#extension-rules) and [Migration](MIGRATION.md).

## Readiness gates

### Purpose

Readiness determines whether specification or implementation work can start.

Record readiness separately from the work item state and execution activity.

Each readiness field contains:

- `value`: a Boolean value.
- `reason`: a non-empty string when `value` is `false`.

### Specification readiness

Use `specifiable.value` to indicate whether specification work can start.

Specification work includes refinement, clarification, assessment and specification writing.

Set `specifiable.value` to `false` when any of the following conditions applies:

- The specification is settled and no revision is necessary.
- A required decision is pending.
- The work item is in a terminal state.
- Specification work is deliberately deferred.
- An unresolved blocker prevents specification work.

Otherwise, set `specifiable.value` to `true` when specification work is necessary.

If new information requires the revision of an approved specification, reassess readiness and record the reason.

### Implementation readiness

Set `implementable.value` to `true` only when all the following conditions are satisfied.

| Condition | Requirement |
|---|---|
| Specification | `spec.state` is `approved` or a permitted `n/a`. |
| Dependencies | Every dependency is authoritatively `done`. |
| Assessments | Each applicable assessment is `resolved` or a permitted `not-required`. |
| Verification | `verification.state` is `defined` or `passed`. |
| Implementation | `implementation.state` is `not-started`. |
| Additional requirements | All applicable external, policy and project requirements are satisfied. |

If any condition is not satisfied, set `implementable.value` to `false` and record the reason.

In the Zafir profile, feature rows always have `implementable.value` set to `false`.

Features close at Step 6.

### Admission and execution

Implementation readiness is a prerequisite for admission.

Before execution, apply the additional admission requirements defined in [Admission](CONCURRENCY.md#admission).

```text
Implementation readiness
           |
           v
    Admission checks
           |
           v
       Execution
```

Do not infer execution activity from readiness.

Consult the external execution system to determine whether work is in progress.

### Readiness updates

Recompute readiness when a change affects an applicable condition.

Recompute readiness for:

- The affected work item.
- Each direct dependent.
- Each indirect dependent.

Record a specific reason for each negative readiness result.

Follow the [Safe update procedure](STATUS-REGISTER.md#safe-update-procedure-for-a-skill).

## Document contract

### Purpose

This section defines the structure of the status register and the requirements for each top-level field.

The status register is a JSON object.

### Applicability

Create new registers from [STATUS.template.json](assets/STATUS.template.json).

Use the schema version declared in each existing register.

If the register uses a compatibility profile, follow [Compatibility profiles](MIGRATION.md#compatibility-profiles).

Do not require migration solely because a newer schema version exists.

### Document structure

The following eight top-level fields are required by this schema.

| Field | JSON type | Purpose |
|---|---|---|
| `schemaVersion` | String | Identify the schema version. |
| `title` | String | Identify the register. |
| `summary` | String | Describe the purpose of the register. |
| `rules` | Array | Define the applicable rules and invariants. |
| `columns` | Array | Define the fields of each work item. |
| `noteColumns` | Array | Define the fields of each note. |
| `table` | Array | Store the current state of each work item. |
| `notes` | Array | Store the history of notes. |

Use semantic versioning for `schemaVersion`.

The `table` and `notes` arrays can be empty when you create the register.

Maintain one current row per work item.

Add new notes at the end of the `notes` array.

Do not modify or delete existing notes.

### Rules

Each rule contains the following fields.

| Field | Purpose |
|---|---|
| `id` | Identify the rule. |
| `text` | Describe the requirement. |

Keep rule identifiers stable.

Example:

```json
{
  "id": "I1",
  "text": "Unique ids."
}
```

### Column descriptors

A column descriptor defines one field of a work item or a note.

Declare work item fields in `columns`.

Declare note fields in `noteColumns`.

Each descriptor must contain the following fields.

| Field | JSON type | Purpose |
|---|---|---|
| `name` | String | Identify the field in the JSON document. |
| `label` | String | Provide a human-readable name. |
| `description` | String | Explain the purpose of the field. |
| `type` | String | Specify the expected data type. |
| `required` | Boolean | Specify whether the field is required in every applicable entry. |

Example:

```json
{
  "name": "id",
  "label": "ID",
  "description": "Unique work item identifier.",
  "type": "string",
  "required": true
}
```

### Conditional requirements

Interpret `required` as follows.

| Value | Meaning |
|---|---|
| `true` | Every entry covered by the descriptor must contain the field. |
| `false` | The field is not required in every entry. Specific rules can require it. |

Check the applicable work item type and process phase before you omit a field.

For example, the descriptor for `plannedFiles` has `required: false`.

The Zafir profile applies the following requirements.

| Work item type | `plannedFiles` |
|---|---|
| `feature` | Not required |
| `slice` | Required |
| `investigation` | Required |

See [Zafir extension fields](ZAFIR-PROFILE.md#zafir-extension-fields).

### Closed vocabularies

A closed vocabulary defines the complete set of permitted values for a field.

Use `enum` to declare these values.

Example:

```json
{
  "name": "kind",
  "label": "Kind",
  "description": "Work item type.",
  "type": "string",
  "required": true,
  "enum": [
    "feature",
    "slice",
    "investigation"
  ]
}
```

Use only the declared values.

Follow [Extension rules](#extension-rules) when changing a closed vocabulary.

### Nested objects

Define the structure of each nested object using one of the following methods:

- Declare the structure in `objectSchema`.
- Reference the section of this schema that defines the structure.

A textual description can provide additional information.

If a nested field uses a closed vocabulary, declare its permitted values in the applicable `enum`.

Example:

```json
{
  "name": "spec",
  "label": "Spec",
  "description": "Specification state and decision.",
  "type": "object",
  "required": true,
  "objectSchema": {
    "state": {
      "type": "string",
      "enum": [
        "proposed",
        "approved",
        "blocked",
        "n/a"
      ]
    },
    "qualifier": {
      "type": "string"
    },
    "decidedOn": {
      "type": "date"
    }
  }
}
```

## Row contract

### Purpose

A row represents one work item in the status register.

Each work item has one current row in the `table` array.

Use the row to record the current state, dependencies, readiness and evidence of the work item.

### Required fields

Each row must contain the following 13 fields.

| Field | Type | Purpose |
|---|---|---|
| `id` | String | Identify the work item uniquely. |
| `name` | String | Describe the work item. |
| `dependsOn` | Array of strings | Identify the work items on which this item depends. |
| `components` | Array of strings | Identify the affected components. |
| `contexts` | Array of strings | Identify the affected contexts. |
| `spec` | Object | Record the specification state. |
| `implementation` | Object | Record the implementation state. |
| `specifiable` | Object | Indicate whether specification work can start. |
| `implementable` | Object | Indicate whether implementation work can start. |
| `assessments` | Object | Record the applicable assessments. |
| `verification` | Object | Record the verification state and requirements. |
| `nextAction` | String | Identify the next action. |
| `evidence` | Object | Record the available evidence. |

Use the permitted values defined in [Normative vocabulary](#normative-vocabulary).

Apply the conditions defined in [Readiness gates](#readiness-gates).

### Optional fields

Use `dependsOnText` to describe dependency conditions that work item identifiers cannot express.

This field is optional.

Additional fields may apply under the selected profile or the project extensions.

### Dependencies

Record dependency identifiers in `dependsOn`.

Use an empty array when the work item has no dependencies.

```json
"dependsOn": []
```

Each identifier must refer to an existing work item.

A work item must not depend on itself.

Do not use `dependsOnText` as a substitute for `dependsOn`.

### Assessments

The `assessments` field contains one object for each applicable assessment.

The generic schema permits an empty object when no assessment is required.

```json
"assessments": {}
```

The Zafir profile requires the `governingContext` assessment.

When you create a Zafir work item, initialise the assessment as follows.

```json
"assessments": {
  "governingContext": {
    "state": "pending"
  }
}
```

Add other assessments when the governing context requires them.

Follow [Zafir extension fields](ZAFIR-PROFILE.md#zafir-extension-fields).

### Evidence

The `evidence` object must contain the following arrays.

| Field | Purpose |
|---|---|
| `commits` | Identify the applicable revisions. |
| `tests` | Record test execution evidence. |
| `specs` | Reference the applicable specifications. |
| `reviews` | Record review evidence. |

Include `browser` when a browser verification was performed.

An evidence array can remain empty until the applicable procedure requires that evidence.

Example of the minimum structure:

```json
"evidence": {
  "commits": [],
  "tests": [],
  "specs": [],
  "reviews": []
}
```

Follow [Evidence rules](#evidence-rules).

### Next action

Use a non-empty string for `nextAction`.

For a non-terminal work item, describe the next action.

If the work item is blocked, identify the action necessary to resolve the blocker.

For a terminal work item, use the exact string `"None"`.

| Implementation state | Example value |
|---|---|
| `not-started` | `"prepare"` |
| `blocked` | `"Obtain the missing domain decision"` |
| `done` | `"None"` |
| `won't-do` | `"None"` |

Do not use `null`, an empty string or a Boolean value.

### Zafir extensions

A Zafir row must also contain the fields required by its work item type and process phase.

Apply the requirements for:

- Features.
- Slices.
- Investigations.

Follow [Zafir profile](ZAFIR-PROFILE.md#zafir-profile) and [Zafir extension fields](ZAFIR-PROFILE.md#zafir-extension-fields).

### Example

The following example represents a slice at the end of Step 4.

The example assumes that:

- The register uses the Zafir profile.
- The feature `invoicing` exists in the register.
- The project declares `api` as a component.
- The project declares `invoicing` as a context.
- The slice has no dependencies.
- The project does not permit concurrent execution of this slice.
- The affected file paths are not yet known.

```json
{
  "id": "invoicing-01",
  "name": "Issue an invoice",
  "kind": "slice",
  "feature": "invoicing",
  "tier": "business",
  "dependsOn": [],
  "components": ["api"],
  "contexts": ["invoicing"],
  "spec": {
    "state": "proposed"
  },
  "implementation": {
    "state": "not-started"
  },
  "specifiable": {
    "value": true
  },
  "implementable": {
    "value": false,
    "reason": "Spec not approved."
  },
  "assessments": {
    "governingContext": {
      "state": "pending"
    }
  },
  "verification": {
    "state": "undefined"
  },
  "nextAction": "prepare",
  "evidence": {
    "commits": [],
    "tests": [],
    "specs": [
      "docs/specs/invoicing/slices/01-issue-invoice.md"
    ],
    "reviews": []
  },
  "parallelAllowed": false,
  "plannedFiles": [],
  "placeholders": {
    "reuses": [],
    "introduces": [],
    "replaces": [],
    "kept": []
  }
}
```

## Note contract

### Purpose

A note records information that helps explain a decision, an event or a change.

Store notes in the `notes` array.

The current row remains the authoritative source of the work item state.

### Note fields

| Field | Type | Requirement | Purpose |
|---|---|---|---|
| `date` | String | Conditional | Record the date of the event or decision. |
| `title` | String | Required | Identify the subject of the note. |
| `body` | String | Required | Describe the event, decision or relevant context. |
| `items` | Array of strings | Conditional | Identify the affected work items. |

Use non-empty strings for `title` and `body`.

Include `date` when the applicable procedure requires a dated note.

This includes decisions, exceptions and deferrals.

Use the `YYYY-MM-DD` date format.

### Work item references

For a project-wide note, the `items` field is optional.

For a note that concerns specific work items, include their identifiers in `items`.

Each identifier must reference an existing row.

A compatibility profile can use a different field name. Declare that name in `noteColumns`.

Follow [Compatibility profiles](MIGRATION.md#compatibility-profiles).

### Note history

Append each new note to the `notes` array.

Do not modify or delete existing notes.

If a previous note contains incorrect information, append a correction.

Do not use a note to override the current state of a row.

### Examples

**Project-wide note**

```json
{
  "title": "Project terminology",
  "body": "The project glossary is in CONTEXT.md."
}
```

**Work item note**

```json
{
  "date": "2026-12-19",
  "title": "Brainstorm approved",
  "body": "The user approved docs/specs/invoicing/brainstorm.md.",
  "items": ["invoicing"]
}
```

## Invariants

### Purpose

An invariant is a condition that must remain true for the register to be valid.

Verify all applicable invariants after each register update.

Preserve the identifiers of the invariants.

### Verification methods

Use the following verification methods.

| Method | Description |
|---|---|
| Automatic | A validator checks the register contents. |
| Manual | A reviewer examines the information and its meaning. |
| Git history | A reviewer or tool examines the applicable commits. |
| Combined | Verification requires more than one method. |

A validator can verify only the conditions that its implementation supports.

Complete the remaining checks using the applicable verification methods.

### Invariants I1 to I16

| ID | Requirement | Method |
|---|---|---|
| I1 | Each work item has a unique `id`. | Automatic |
| I2 | Each dependency references an existing work item. A work item cannot depend on itself. | Automatic |
| I3 | The dependency graph contains no cycles, except where the generic schema permits explicitly defined cycle rules. The Zafir profile prohibits cycles. | Automatic |
| I4 | Each state belongs to its declared vocabulary. | Automatic |
| I5 | A `qualifier` does not encode an additional state. | Manual |
| I6 | When `implementable.value` is `true`, all implementation readiness requirements are satisfied. | Combined |
| I7 | When the implementation state is terminal, both readiness values are `false`. | Automatic |
| I8 | When `implementation.state` is `done`, `verification.state` is `passed`. | Automatic |
| I9 | A completed work item has at least one immutable revision and the required test evidence. | Combined |
| I10 | Each blocked object identifies its specific blocker in its own `qualifier`. | Combined |
| I11 | When `implementation.state` is `won't-do`, the decision or successor is recorded. | Combined |
| I12 | Each negative readiness result has a specific reason. | Combined |
| I13 | Component and context names belong to their declared vocabularies. | Automatic |
| I14 | Each date is a valid calendar date in the `YYYY-MM-DD` format. | Automatic |
| I15 | Each work item identifier in a note references an existing row. | Automatic |
| I16 | A commit that changes a work item state includes the corresponding register update. | Git history |

### Verification responsibilities

Run the applicable register validator.

Identify the invariants that the validator cannot verify completely.

Perform the remaining checks using the register, the applicable specifications, the recorded decisions and the Git history.

Do not report successful validation while an applicable invariant remains unverified.

Follow the [Safe update procedure](STATUS-REGISTER.md#safe-update-procedure-for-a-skill).

## State transitions

### Purpose

A state transition changes the recorded state of a work item.

Apply transitions independently to the specification, implementation, assessments and verification.

Use only the values defined in [Normative vocabulary](#normative-vocabulary).

Validate each transition before updating the register.

The tables do not list every possible transition. For an unlisted transition, consult the applicable procedure.

### Specification transitions

| Current state | New state | Condition |
|---|---|---|
| `proposed` | `approved` | The user approves the applicable specification version. |
| `proposed` | `blocked` | A required source, decision or dependency is missing. |
| `blocked` | `proposed` | The blocker is resolved. |
| `approved` | `proposed` | A change requires a new approval. |

Use `n/a` only when the applicable procedure permits work without a separate specification.

Do not restore an approval automatically when a blocker is resolved.

### Implementation transitions

| Current state | New state | Condition |
|---|---|---|
| `not-started` | `blocked` | An unresolved condition prevents implementation. |
| `blocked` | `not-started` | The blocker is resolved. |
| `not-started` | `done` | All applicable completion requirements are satisfied. |
| `not-started` | `won't-do` | A decision ends the work without completion. |
| `blocked` | `won't-do` | A decision ends the blocked work without completion. |

Resolving a blocker does not automatically authorise execution.

Recompute readiness and apply the applicable admission rules.

### Assessment transitions

| Current state | New state | Condition |
|---|---|---|
| `pending` | `resolved` | The assessment is complete and the required evidence is recorded. |
| `pending` | `blocked` | A missing source or decision prevents completion. |
| `blocked` | `pending` | The blocker is resolved but the assessment is incomplete. |
| `blocked` | `resolved` | The blocker is resolved and the assessment is complete. |

Use `not-required` only when the applicable rules permit it.

Record the reason.

### Verification transitions

| Current state | New state | Condition |
|---|---|---|
| `undefined` | `defined` | The required tests and commands are recorded. |
| `defined` | `passed` | The required verification passes. |
| `defined` | `failed` | The required verification fails. |
| `failed` | `passed` | Verification passes after corrective action. |
| `passed` | `failed` | A subsequent verification fails. |

Record verification results against the applicable implementation revision.

### Terminal states

The terminal implementation states are `done` and `won't-do`.

For both states:

- Set `specifiable.value` to `false`.
- Set `implementable.value` to `false`.
- Record the applicable reasons.
- Set `nextAction` to `"None"`.

For `done`, record the required completion evidence.

For `won't-do`, record the decision or identify the successor.

### Corrections and successors

Preserve the `done` state of correctly completed work.

Create a successor when new requirements arise after completion.

Revert a `done` state only when the original completion was incorrect.

When correcting an incorrect completion:

1. Record the reason in a dated note.
2. Restore the applicable non-terminal state.
3. Recompute readiness for the affected work item and its dependents.
4. Update the affected evidence and next action.

Follow [Readiness gates](#readiness-gates) after each applicable transition.

## Evidence rules

### Purpose

Evidence demonstrates what happened during the execution of a work item.

Use evidence to verify the reported result against the applicable revision.

### Evidence requirements

Distinguish planned verification from executed verification.

| Field | Purpose |
|---|---|
| `verification.tests` | Identify the planned tests. |
| `verification.commands` | Identify the commands required to perform verification. |
| `evidence.tests` | Record the evidence of executed tests. |
| `evidence.commits` | Identify the applicable revisions. |

A planned test does not demonstrate that the test was executed.

A non-empty evidence field does not guarantee that its contents are valid.

Follow [Versioned evidence](STANDING-RULES.md#versioned-evidence).

### Evidence families

Use the following evidence families.

| Family | Contents |
|---|---|
| `commits` | Identifiers of the applicable revisions. |
| `tests` | Evidence of test execution. |
| `specs` | References to the applicable specifications. |
| `reviews` | Evidence of completed reviews. |
| `browser` | Evidence of browser verification. |

Follow the [Row contract](#row-contract) for the required fields.

### Evidence references

Each evidence reference must permit verification of the applicable result.

Reference existing sources instead of duplicating their contents.

When Rule Z7 applies, use the Git history to identify slice phase commits.

For slice rows, record `base` in `evidence.commits`.

For completed feature rows, record the integration commit identifiers of the applicable slices.

Follow [Rules Z1–Z7](ZAFIR-PROFILE.md#rules-z1z7) and the applicable compatibility profile.

### Evidence extensions

A project can define additional evidence families.

Declare each additional family in the structure of the `evidence` object.

Preserve the meaning of existing evidence families.

Follow [Extension rules](#extension-rules).

## Extension rules

### Purpose

A schema extension adds information that the project requires.

Preserve the existing schema requirements and the meaning of existing fields.

### Field declarations

Declare each extension in the applicable location.

| Extension | Declaration |
|---|---|
| Work item field | `columns` |
| Note field | `noteColumns` |
| Nested field | Parent `objectSchema` or an explicit schema reference |
| Closed vocabulary | Applicable `enum` |
| Evidence family | Structure of the `evidence` object |
| Invariant | `rules` |

Follow the [Document contract](#document-contract).

Keep the current work item state in its row.

Keep historical information in notes.

Keep policy definitions in their authoritative sources.

### Vocabulary extensions

Declare each new value in the applicable closed vocabulary.

Use consistent names for components and contexts.

Do not introduce multiple names for the same component or context.

For example, use one name for `DB` and `database` when both identify the same component.

When adding a new state:

1. Define its meaning.
2. Identify its effect on existing requirements.
3. Determine whether the change is backward-compatible.
4. Define the applicable migration rules.
5. Update the schema version.

### Schema version changes

Use semantic versioning.

```text
MAJOR.MINOR.PATCH
  |     |     |
  |     |     +-- Compatible correction
  |     |
  |     +-------- Compatible extension
  |
  +-------------- Incompatible change
```

Apply the following rules.

| Change | Version component |
|---|---|
| Add a backward-compatible optional field. | Minor |
| Add a component or context value. | Minor |
| Add a backward-compatible evidence family. | Minor |
| Rename an existing field. | Major |
| Remove an existing permitted value. | Major |
| Change the meaning of an existing field or value. | Major |
| Introduce a requirement that invalidates previously valid registers. | Major |

Evaluate compatibility before assigning a version to any other change.

### Compatibility and migration

Preserve the declared schema version of existing registers until the user approves a migration.

Respect the field names, vocabularies and mappings of declared compatibility profiles.

Do not automatically rename existing fields or normalise historical values.

Use the approved vocabulary when creating new registers.

Follow [Migration](MIGRATION.md).

<a id="completion-criterion"></a>

## Register conformance

### Purpose

Register conformance indicates whether the register satisfies all applicable schema requirements.

A conforming register can contain incomplete, deferred or blocked work items.

Register conformance does not indicate that all work is complete.

### Conformance requirements

A register conforms when all the following conditions are satisfied.

| Element | Requirement |
|---|---|
| Document | The document satisfies the applicable document contract. |
| Rows | Each row satisfies the applicable row contract. |
| Notes | Each note satisfies the applicable note contract. |
| Vocabulary | Each closed vocabulary is declared or covered by a compatibility profile. |
| Invariants | All applicable invariants are satisfied. |
| Readiness | Each readiness value follows the applicable conditions. |
| State transitions | Each recorded transition is valid. |
| Evidence | Each work item has the evidence required by its current state. |
| Terminal states | Each terminal state has its decision or completion evidence. |
| Zafir profile | All applicable Zafir requirements are satisfied. |
| Extensions | Each extension satisfies the applicable extension rules. |
| Adopted options | Each adopted option satisfies its requirements. |

### Verification requirements

Use the applicable verification methods.

```text
Automatic validation
         +
Manual verification
         +
Git history verification
         |
         v
Register conformance
```

Run the applicable validator.

Review its errors, warnings and verification limitations.

Complete all applicable checks that the validator cannot perform.

Do not declare conformance while a required check remains incomplete or an applicable requirement remains unsatisfied.
