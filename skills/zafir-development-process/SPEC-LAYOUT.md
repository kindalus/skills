# Specification and commit rules

## Purpose

Use the [index](#document-index) to find the rules for specifications and slice commits.
Read each applicable section before the task. Consult examples as needed.

At the first slice approval, check [renderer adoption](#renderer-adoption) even if the user did not request HTML.

Follow the applicable development procedure in [SKILL.md](SKILL.md#procedures-and-references).

See [Terms](TERMS.md#terms) for the process vocabulary.

## Document index

Use the following table to locate the rules that apply to your task.

| Task | Section |
|---|---|
| Locate or name a specification | [File structure and naming](#file-structure-and-naming) |
| Request or verify approval | [Specification approval](#specification-approval) |
| Generate or verify an HTML presentation | [HTML presentations](#html-presentations) |
| Create or update a slice spec | [Slice spec contents](#slice-spec-contents) |
| Define architecture or feature design | [Architecture vs feature design](#architecture-vs-feature-design) |
| Select a profile or architecture style | [Profile and architecture style](#profile-and-architecture-style) |
| Locate the status register | [Status register](#status-register) |
| Determine when and what to commit | [Commit phases of a slice](#commit-phases-of-a-slice) |

## File structure and naming

### Purpose

Define the location, name and identifier of each specification document.

### Default directory structure

Store project specifications in `docs/specs/` unless the repository instructions specify another location.

```text
docs/specs/
 |
 +-- STATUS.json
 +-- architecture.md
 |
 +-- <feature-slug>/
      |
      +-- brainstorm.md
      +-- design.md
      |
      +-- slices/
           |
           +-- 01-<slice-slug>.md
           +-- 02-<slice-slug>.md
```

### Project files

Each project has the following files.

| File | Purpose |
|---|---|
| `STATUS.json` | Record the current state of the development work. |
| `architecture.md` | Define the project architecture, profile, constraints and architectural decisions. |

Maintain one logical status register per project.

Maintain one architecture document throughout the life of the project.

Update the existing architecture document when an approved decision changes the architecture.

Preserve previous decisions and their history.

### Feature files

Create a separate directory for each feature.

Use the feature slug as the directory name.

| File or directory | Purpose |
|---|---|
| `brainstorm.md` | Record the feature requirements and the result of Step 2. |
| `design.md` | Record the feature design from Step 3.2, unless deferred. |
| `slices/` | Store the slice specifications for the feature. |

For a new project, use the project slug as the directory name for the first brainstorm.

After approval, `brainstorm.md` becomes the authoritative specification of the feature requirements.

### Naming conventions

Use the following rules for new project, feature and slice slugs.

- Use the project vocabulary.
- Use lowercase letters.
- Remove diacritical marks.
- Use digits when necessary.
- Separate words with a hyphen.
- Do not use spaces.

Examples:

| Name | Slug |
|---|---|
| Gestão de Facturação | `gestao-de-facturacao` |
| Customer Account | `customer-account` |
| Sales Orders | `sales-orders` |
| SEPA 2026 | `sepa-2026` |

Preserve existing names unless the user explicitly approves a migration.

### Slice numbering

Number slices independently within each feature.

- Start at `01`.
- Use at least two digits.
- Add leading zeros when necessary.
- Use additional digits when the number exceeds `99`.
- Keep the assigned number throughout the life of the slice.
- Do not reuse the number of a deleted or cancelled slice.

Use the same slice number in the file name and the register identifier.

| Element | Format |
|---|---|
| Feature identifier | `<feature-slug>` |
| Slice identifier | `<feature-slug>-NN` |
| Slice file name | `NN-<slice-slug>.md` |

`NN` represents the assigned slice number.

The slice number identifies the slice. The register determines the execution order.

Do not renumber slices when the execution order changes.

Follow the applicable dependency and admission rules when determining execution order.

#### Example

```text
docs/specs/invoicing/
 |
 +-- brainstorm.md
 +-- design.md
 +-- slices/
      +-- 01-create-invoice.md
      +-- 02-calculate-tax.md
      +-- 03-print-invoice.md
```

| Slice identifier | File name | Execution priority |
|---|---|---:|
| `invoicing-01` | `01-create-invoice.md` | 1 |
| `invoicing-03` | `03-print-invoice.md` | 2 |
| `invoicing-02` | `02-calculate-tax.md` | 3 |

### Lite projects

Use one `brainstorm.md` for the project by default.

Use the project slug as the directory name.

Add subsequent requirements to the existing brainstorm according to the [Lite project](SHORT-PATHS.md#lite-project) procedure.

If the user requests a separate feature:

1. Create a directory for that feature.
2. Create a separate `brainstorm.md`.
3. Start an independent slice numbering sequence.
4. Preserve the project's active profile.

<a id="files"></a>

## Specification approval

### Approval authority

The user approves the Markdown document.

Identify each document by its path and version.

An HTML presentation is optional. It does not replace the Markdown document.

### Version identification

Use the following rules to identify the version presented for approval.

| File condition | Version identifier |
|---|---|
| The file matches its committed version. | Commit SHA |
| The file contains uncommitted changes. | File SHA-256 |
| The file has not been committed. | File SHA-256 |

Calculate the SHA-256 from the exact file presented to the user.

Preserve a verifiable reference to that version.

### Slice approval

Apply this procedure at Step 5.4, when an amendment requires approval and before each transition to `spec approved`.

Present:

- The path and version of the slice spec.
- Each unresolved decision.
- The available options and their consequences.
- A recommendation for each decision.

Obtain explicit user approval.

#### Multiple slices

Group all slices ready for approval in the same decision round into one request.

Identify each slice and its version separately.

The user can approve all, some or none of the slices.

Record each approval separately.

Joint approval does not authorise concurrent execution.

### Approval records

Record each slice approval in the slice spec and the status register.

Include:

- The approval date.
- The path of the approved document.
- The identifier of the approved version.

Preserve the reference to the version presented for approval.

Adding the approval record to the document does not invalidate the approval.

Do not replace the approved version identifier with the identifier of the updated file.

### Changes and reapproval

Request approval again when a change affects:

- The scope.
- The expected behaviour.
- A success condition.
- An approved acceptance scenario.

If such a change occurs before approval, present the updated version in a new request.

The following changes do not require another approval:

- Spelling corrections that preserve the meaning.
- Formatting changes that preserve the meaning.
- Addition of the approval record.

Apply the applicable amendment procedure for changes during implementation.

### Approval verification

When you resume work:

1. Locate the recorded approval.
2. Identify the approved version.
3. Compare the current content with the approved content.
4. Determine whether the approval still covers the current content.

Reuse the approval only if it remains valid.

If you cannot verify the approval, request approval again.

## HTML presentations

### Purpose

An HTML presentation provides a visual representation of a specification.

The Markdown document remains the authoritative source.

An HTML presentation is never required for approval.

### Generation rules

Generate or update an HTML presentation only when the user explicitly requests it.

Apply this rule to all project profiles.

When the user requests a presentation:

1. Identify the requested Markdown version.
2. Check whether a presentation of that version already exists.
3. Reuse the existing presentation if it corresponds to the requested version.
4. Otherwise, generate a new presentation.
5. Provide the paths of both the Markdown and HTML files.

Do not regenerate presentations automatically when the Markdown changes.

Do not edit generated HTML manually.

### File naming and storage

Store each presentation in the same directory as its Markdown source.

Use the following format for new presentations.

```text
<source-name>.<sha256>.deck.html
```

| Element | Meaning |
|---|---|
| `<source-name>` | Markdown file name without the `.md` extension. |
| `<sha256>` | Full SHA-256 hash of the Markdown source. |

Example with abbreviated hashes:

```text
slices/
 |
 +-- 01-create-invoice.md
 +-- 01-create-invoice.a31f...deck.html
 +-- 01-create-invoice.b82e...deck.html
```

Preserve the names and contents of existing presentations.

Do not overwrite previous versions.

### Presentation generators

Use the applicable generator.

| Markdown source | Generator |
|---|---|
| `brainstorm.md` | `html-slide-deck` |
| `architecture.md` | `html-slide-deck` |
| `design.md` | `html-slide-deck` |
| Slice spec | Project's deterministic renderer |

Do not use `html-slide-deck` to generate slice presentations. Its output is not reproducible.

### Slice presentation requirements

Use a deterministic renderer under version control in the project.

The renderer must:

- Accept Markdown as input.
- Generate HTML as output.
- Embed the SHA-256 hash of the Markdown source.
- Preserve the complete Markdown text in the HTML.
- Verify that the extracted Markdown matches the original source exactly.
- Produce identical output bytes for identical inputs.

Preserve all previous approval annexes without changing their contents.

#### Renderer adoption

If the project has no compatible renderer, adopt `scripts/render_slice_deck.py` from this skill at the first slice approval.

1. Copy the renderer to the project's scripts directory.
2. Include it in the Phase 1 commit of that slice.
3. Run it from the repository root when a presentation is requested.

The project may replace the renderer with another compatible renderer through a recorded decision.

### Verification

The reviewer must verify each generated slice presentation.

Use the exact Markdown version that generated the presentation.

Run the renderer with `--check` to verify that the output is identical.

A subsequent approval record in the Markdown document does not invalidate an earlier presentation.

Do not regenerate an earlier presentation from a later Markdown version.

### Commit rules

Include a presentation in the applicable commit only when the user requested its generation or update.

Do not generate or update a presentation solely to complete a commit.

For `lite` projects:

- Generate slice presentations on request.
- Exclude them from the approval procedure.
- Exclude them from the Phase 1 commit.

The renderer adoption rules remain applicable.

## Slice spec contents

### Purpose

The slice spec defines what the slice must deliver and how to verify it.

Maintain the same specification throughout the life of the slice.

Add information as the work progresses.

### Step 4 — Initial specification

Create the slice spec during planning.

#### References

Reference the following documents:

- The applicable `brainstorm.md`.
- The applicable sections of `architecture.md`.
- The applicable `design.md`, if it exists.

For a shared rule, cite the applicable section of the approved source and state how it affects this slice. Avoid copying the full rule. Keep the slice objective, exclusions, success conditions and verification criteria in the slice spec.

#### Scope

Record:

- The objective of the slice.
- The behaviour to deliver. For an investigation, record the question, time limit and expected result from the [investigation procedure](SLICE-DISCIPLINE.md#investigations) instead.
- The explicit exclusions.
- The success conditions.
- The applicable decisions, domain rules and constraints.
- References to the applicable governing context.

#### Classification and size

Record the slice lane and the evidence for the impact and risk according to [Slice classification](CLASSIFICATION.md#slice-classification).

If the project defines a size ceiling, record it in the slice spec.

If the slice exceeds the threshold defined by the project, record the justification.

Do not invent a size ceiling.

Apply the [Lane, size and splitting](SLICE-DISCIPLINE.md#lane-size-and-splitting) rules.

#### Dependencies and placeholders

Identify:

- Existing implementations that the slice will reuse.
- Dependencies on other slices.
- Placeholders that the slice will introduce.
- Placeholders that the slice will replace.

For each planned placeholder, record:

- Its name.
- The dependency it represents.
- Its contract.
- Its planned location.
- Whether it performs a security function.

Follow [Contracts and placeholders](SLICE-DISCIPLINE.md#contracts-and-placeholders).

#### Envelope forecast

Record the known repository-relative paths that the slice is expected to change.

Include the applicable areas if the project uses them.

If the paths are unknown, state that they are unknown.

Do not invent paths.

### Steps 5.1 to 5.4 — Preparation

Refine the initial specification before approval.

For an investigation, use the criteria and methods in the [investigation procedure](SLICE-DISCIPLINE.md#investigations) in place of seams, scenarios, feasibility designs and planned contract suites. Keep the other lane requirements.

Confirm the applicable lane and review the scope, decisions, dependencies and constraints.

Record:

- The applicable impact map.
- The seams and the reason for each seam.
- The acceptance scenarios.
- The feasibility design for each scenario.
- The behaviours that each planned contract test suite must verify.
- The delivery package, when required.

Use the [preparation table](PREPARATION.md#proportionality) to determine which items apply and how much detail to record.

At Step 5.4, obtain user approval for the applicable version of the slice spec.

### Step 5.5 — Implementation

For an investigation, follow the [investigation procedure](SLICE-DISCIPLINE.md#investigations) instead of the Stage 1 plan and derived scenario instructions below.

#### Stage 1 — Implementation plan

Follow [Stage 1 — Plan](IMPLEMENTATION.md#stage-1--plan). Reuse the task order, scenarios, planned checks and scope already in the slice spec. Add only missing details.

#### Derived scenarios

When implementation reveals an additional scenario within the approved scope:

1. Add the scenario to the slice spec.
2. Mark it as derived.
3. Record its feasibility design.

If the discovery changes the approved scope or expected behaviour, stop the affected work.

Follow [Scope changes](IMPLEMENTATION.md#scope-changes).

### Step 5.7 — Final review

Verify that the slice spec reflects the approved scope and amendments. Check the implementation decisions and scenarios for an implementation slice. Check the result and supporting evidence for an investigation.

Verify that all applicable references are current.

Do not change the scope of an implemented slice.

Create a future slice for new behaviour.

### Amendments

Maintain a dated record of amendments in the slice spec.

Record each amendment when it occurs.

Include the applicable decision or authorisation.

Follow [Scope changes](IMPLEMENTATION.md#scope-changes) and [Mechanical amendment classes](IMPLEMENTATION.md#mechanical-amendment-classes).

### Consistency with the status register

The slice spec describes the work and its verification.

The status register tracks the execution of the work.

Keep information common to both documents consistent.

| Information | Slice spec | Status register |
|---|---|---|
| Dependencies | Description and purpose | Applicable dependency identifiers |
| Planned paths | Envelope forecast | `plannedFiles` |
| Planned areas | Applicable areas | `areas`, when adopted |
| Placeholders | Purpose and contract | Registration and replacement |
| Approval | Approved specification | Approval state and evidence |
| Amendments | Dated amendments | Applicable register updates |

When the planned paths are unknown, use `plannedFiles: []` in the status register.

Follow [STATUS-REGISTER.md](STATUS-REGISTER.md) and [REGISTER-SCHEMA.md](REGISTER-SCHEMA.md).

## Architecture vs feature design

### Purpose

The project architecture defines the structure and common rules of the software.

The feature design defines how a feature fits into the project architecture.

| Property | Project architecture | Feature design |
|---|---|---|
| File | `architecture.md` | `design.md` |
| Scope | Project | Feature |
| Quantity | One per project | One per feature, unless deferred |
| Defined at | Step 3.1 | Step 3.2 |
| Can be deferred | No | Yes |

Define the project architecture before the feature design.

### Project architecture

Maintain one `architecture.md` throughout the life of the project.

Include the following information:

- Project profile and architecture style.
- Technology stack.
- Technology choices that restrict future alternatives.
- System structure.
- Module map and public interfaces.
- Constraints and principles.
- Cross-cutting conventions.
- Architectural decisions.

Update the existing document when the architecture changes.

Preserve previous decisions and their history.

For `lite` projects, follow the [Lite project](SHORT-PATHS.md#lite-project) procedure. A module map is not required.

### Feature design

Create a `design.md` for each feature unless the design is deferred.

Describe:

- The existing modules and interfaces that the feature uses or changes.
- The new modules and interfaces that the feature requires.
- How the feature fits into the project architecture.
- Each approved deviation from the architecture and its reason.

Reference `architecture.md` instead of repeating its contents.

If the feature requires an architecture change, return to Step 3.1.

#### Design deferral

Check whether the approved documents explain enough to define the work and its dependencies. Consider how modules interact, who owns shared data and how failures affect other operations.

- If a missing design decision prevents planning, explain the consequence and recommend a feature design. Do not defer by default in this case.
- If the documents are sufficient and only implementation details remain, apply the `lite` default or recommend deferral in a `full` project. Do not repeat a decision that still applies.

A deferral permits planning only the work supported by approved sources. This can include an [investigation](SLICE-DISCIPLINE.md#investigations). Resolve missing requirements in Step 2 and architecture changes in Step 3.1.

| Profile | Deferral rule |
|---|---|
| `full` | Defer the design only when the user explicitly requests or approves the deferral. |
| `lite` | Defer the design by default. Apply this default only when the approved sources support planning. |

Record the deferral in the [status register](STATUS-REGISTER.md#steps-31-and-32--feature). Keep the approved `brainstorm.md` unchanged if the only change is the deferral. Preserve earlier deferral records.

Do not defer the project architecture.

### Cross-cutting conventions

A cross-cutting convention is a project rule that applies to multiple modules, features or slices.

Define each convention once in `architecture.md`.

Examples include:

- Time sources and timestamp fields.
- Lock acquisition order.
- Database trigger and default value policies.
- Identifier formats and naming rules.
- Ownership of shared fields.

Define the applicable conventions before you divide a feature into slices.

Reference the conventions in the applicable slice specifications.

Do not decide the same convention independently for each slice.

Treat the addition or modification of a cross-cutting convention as an architecture change.

### Architecture changes

An architecture change modifies the approved structure, constraints or common rules of the project.

Return to Step 3.1 for each change marked `Yes` in the table.

| Change | Architecture change |
|---|---|
| Create a module. | Yes |
| Introduce a technology. | Yes |
| Create an interface between modules or contexts. | Yes |
| Change a public contract between modules or contexts. | Yes |
| Add or change a cross-cutting convention. | Yes |
| Use an existing approved interface. | No |
| Change the internal implementation of a module without affecting the approved architecture. | No |

When an architecture change is necessary:

1. Stop the affected work.
2. Return to Step 3.1.
3. Update `architecture.md`.
4. Add a `Decisions` entry.
5. Obtain user approval for the updated document by path and version.
6. Update the architecture state in the status register.
7. Update the references in `design.md`, if it exists.
8. Resume the affected work.

Apply this procedure even if you identify the change during implementation.

### Pending architecture changes

Apply [Rule Z2](ZAFIR-PROFILE.md#rules-z1z7).

Only one feature at a time can have the following state:

```text
architecture.state = pending-change
```

The same feature can have multiple related architecture changes pending approval.

If another feature requires an architecture change:

1. Wait for the pending architecture changes to be resolved.
2. Record the reason for the wait in a dated register note.

Do not assign `pending-change` to the second feature while the first feature has that state.

### Architectural decisions

Record architectural decisions in the `Decisions` section of `architecture.md`.

Each entry must contain a title and one to three sentences.

Include:

- The context.
- The decision.
- The reason for the decision.

#### Mandatory entries

Create a `Decisions` entry when:

- An architecture change requires one.
- A profile or architecture style change requires one under [Changes and approval](#changes-and-approval).
- Another applicable rule explicitly requires one.

#### General criteria

For all other decisions, create an entry only if all three conditions apply.

1. The decision is difficult to reverse.
2. The decision would surprise a future reader.
3. The decision required a choice between alternatives with competing advantages and disadvantages.

### Decisions and deliberations

Keep the authoritative architectural decision in `architecture.md`.

If `docs/wiki/` exists:

- Record durable deliberations in the wiki.
- Link the decision to the applicable wiki page.
- Link the wiki page to the decision.

If `docs/wiki/` does not exist, include the information necessary to understand the decision in `architecture.md`.

Do not create a wiki automatically.

Follow [Decisions and deliberations](GOVERNING-CONTEXT.md#decisions-and-deliberations).

## Profile and architecture style

### Purpose

The project profile determines which development process rules apply.

The architecture style determines how to organise the software.

Select the project profile and the architecture style independently.

### Required headers

Start `architecture.md` with the following two lines.

```text
Profile: <profile>
Architecture style: <style>
```

Both fields are mandatory.

| Field | Permitted values |
|---|---|
| Profile | `full`, `lite` |
| Architecture style | `DDD`, `DDD-lite`, another named style or `none` |

Example:

```text
Profile: full
Architecture style: DDD
```

### Project profile

Each project has one active profile.

| Profile | Applicable procedure |
|---|---|
| `full` | The standard development process. |
| `lite` | The [Lite project](SHORT-PATHS.md#lite-project) procedure. |

Recommend `lite` for small projects with few business rules and mostly CRUD operations.

Examples include simple data entry forms, scripts and thin adapters.

If in doubt, recommend `full`.

The user selects the profile.

For a new project, follow this sequence.

1. At Step 0, use `full` by default.
2. At Step 2, recommend a profile and explain why.
3. Record the user's provisional choice.
4. At Step 3.1, ask the user to confirm or change the provisional choice.
5. Record the confirmed profile in `architecture.md`.

Do not select `lite` automatically.

### Architecture style

The user selects the architecture style.

At Step 3.1, present the [Architecture guideline](ARCHITECTURE-GUIDELINE.md) once per project.

Explain why the recommended style is suitable or unsuitable for the project.

Do not present the recommendation if the user has already:

- Selected an architecture style.
- Selected `none`.
- Decided to preserve the existing architecture.

The user can request a new assessment at any time.

Record the user's choice in `architecture.md`.

If the user selects `none`, do not impose an architecture style.

If the user adopts a style:

- Apply the style during implementation at Step 5.5.
- Verify compliance with the style at Step 5.7.

### Existing projects

Preserve the approved profile and architecture style.

If a required field is missing, use the following rules.

| Condition | Action |
|---|---|
| The profile is missing. | Recommend a profile and request confirmation. |
| The architecture style is missing and identifiable. | Describe the observed style and request confirmation. |
| The architecture style is missing and cannot be identified. | Recommend `none` and request confirmation. |
| `architecture.md` does not exist. | Follow the existing project procedure in [Step 3.1](PLANNING.md#31-project-architecture-docsspecsarchitecturemd). |

Do not treat an observation as an approved decision.

### Changes and approval

The user can change the project profile or architecture style at any time.

Obtain user approval by path and version for the initial `architecture.md` and every [architecture change](#architecture-changes).

For other edits, compare the document with the approved version. Reuse the [verified approval](#approval-verification) only for spelling or formatting corrections that preserve meaning and for the addition of the approval record. Keep the original approval reference. If any other edit is present or the effect is uncertain, obtain approval for the updated document.

Use the following rules to determine when a `Decisions` entry is mandatory.

| Decision | Mandatory entry |
|---|---|
| Select the initial profile. | No |
| Change from `lite` to `full`. | No |
| Change from `full` to `lite`. | Yes |
| Adopt an architecture style. | Yes |
| Select `none` initially. | No |
| Change an adopted architecture style. | Yes |
| Replace an adopted architecture style with `none`. | Yes |

A mandatory entry takes precedence over the general criteria for `Decisions` entries.

For all other cases, apply the general criteria.

Preserve previous decisions and their history.

## Status register

### Location and storage

Maintain one logical status register per project.

The default location is `docs/specs/STATUS.json`.

Use a different location when the repository instructions specify one.

Do not create independent status registers for individual features.

If the project uses [partitioned storage (Z8)](REGISTER-OPTIONS.md#opt-in-options-schema-310):

- Store rows and notes in the applicable files.
- Use the project script to generate the aggregate register.
- Do not edit the aggregate register directly.

### Contents

The status register records:

- Work items and their execution states.
- Dependencies between work items.
- Readiness for specification and implementation.
- Approvals and verification evidence.
- Execution notes.
- References to specifications, wiki pages and commits.

Keep requirements, architecture and design in their applicable specifications.

The current row determines the state of each work item.

Historical notes do not override the current row.

### Procedures

Read the applicable document before you perform an operation on the register.

| Operation | Document |
|---|---|
| Read or update | [STATUS-REGISTER.md](STATUS-REGISTER.md) |
| Create, validate or extend | [REGISTER-SCHEMA.md](REGISTER-SCHEMA.md) |
| Migrate | [MIGRATION.md](MIGRATION.md) |

## Commit phases of a slice

### Purpose

A commit phase identifies the purpose of a slice commit.

Each phase can contain one or more commits.

| Phase | Purpose |
|---|---|
| `1` | Record the approved slice specification. |
| `2` | Implement and test the slice. |
| `3` | Record the completion of the slice. |
| `integration` | Integrate the slice and record the integration evidence. |

### Commit timing

Create each required commit when the applicable procedure specifies it.

Do not postpone required commits until the end of the slice.

Combine commits only when the applicable procedure explicitly permits it.

Follow the commit instructions in:

- [Preparation](PREPARATION.md).
- [Implementation](IMPLEMENTATION.md).
- [Concurrency and integration](CONCURRENCY.md).

### Phase 1 — Preparation

Create a separate Phase 1 commit at the end of Step 5.4, after the user approves the slice spec.

Include:

- The approved slice spec.
- The applicable status register updates.
- The wiki pages created or updated during preparation.
- The terms added to `CONTEXT.md` during preparation.
- The HTML presentation, when applicable.
- The deterministic renderer, when adopted during this phase.

Apply the [HTML presentation commit rules](#commit-rules).

The integrator creates this commit on the integration branch.

Use the Phase 1 commit as the `base` of the slice branch.

Apply the [admission requirements](CONCURRENCY.md#admission) before starting Step 5.5.

### Phase 2 — Implementation

Create Phase 2 commits on the slice branch during Step 5.5.

For an investigation, use the following rules instead of the implementation commit sequence and refactoring rules below.

- In the first Phase 2 commit, reference the approved method. Include the documented findings and available evidence. Include the result if available.
- Record `base`, `evidence.commits` and `nextAction` as specified in [Step 5.5](STATUS-REGISTER.md#step-55--implementation).
- Include subsequent findings and the final result as they become available. Update the register when its contents change. Continue with the applicable Phase 3 and integration sequence.

#### Commit sequence

| Commit | When | Technical contents |
|---|---|---|
| Skeleton | Stage 2, when new types or signatures are required. | Declarations, fail-closed implementations and applicable M1 changes. |
| Test plumbing | Stage 2, when existing test support cannot reach the target operation or observe its result. | Only the changes necessary to enable the tests. |
| Tests | Stage 2, before implementing the behaviour. | All planned tests, their local setup and the [RED summary](IMPLEMENTATION.md#stage-2--write-all-the-slices-tests-the-red). |
| Green step | Stage 3, after the applicable tests pass. | The changes that make those tests pass. |
| Refactor | After all slice tests pass and before verification and review. | Refactoring changes only. |

A green-step commit may contain several related green steps when they form one logical change.

#### First Phase 2 commit

The first Phase 2 commit can be a skeleton, test plumbing or tests commit.

Include the following items in that commit:

- The applicable technical changes.
- Any changes needed to complete the Stage 1 plan in the slice spec.
- The required status register updates, including `base`, `evidence.commits` and `nextAction`.

Restrictions on technical contents do not exclude mandatory documentation or register updates.

#### Subsequent Phase 2 commits

Include the documentation that corresponds to each change.

This can include:

- Derived scenarios and their tests.
- Updated domain terms.
- Wiki deliberations.
- Applicable amendments.
- Placeholder updates.

Include the status register only when its contents change.

#### Refactoring

Follow the [refactoring check in Stage 3](IMPLEMENTATION.md#stage-3--turn-the-tests-green-one-at-a-time). Commit refactoring changes separately in Phase 2. If no change is needed, include the result in the next required commit unless it is already recorded.

### Phase 3 — Completion

In the normal execution sequence, create the Phase 3 commit at the end of Step 5.7.

Include:

- Review corrections.
- The final slice spec.
- Verification evidence from Step 5.6.
- Review evidence from Step 5.7.
- The applicable status register updates.

Step 5.6 does not require a separate commit.

The `done` state on the slice branch remains provisional until integration.

When Phase 3 contains only documentation changes, apply the verification rules in [Green means the whole gate](STANDING-RULES.md#green-means-the-whole-gate).

### Integration

Follow the [Integration queue](CONCURRENCY.md#integration-queue) procedure.

When the integration branch has changed, update the slice branch by merge.

Preserve the existing phase commits and their identifiers.

For individual integration, use `git merge --no-ff`.

Record:

- The reconciled status register.
- The applicable integration evidence.
- The verification results for the combined tree.

For batch integration, follow the [Batches](CONCURRENCY.md#batches) procedure.

Each element has its own merge. The batch has a closure commit.

### Execution sequences

#### Normal sequence

```text
Step 5.4   Phase 1
              |
Step 5.5   Phase 2
              |
Step 5.6   Verification
              |
Step 5.7   Review
              |
           Phase 3
              |
           Integration
              |
           Completion
```

#### Merge queue sequence

```text
Step 5.4   Phase 1
              |
Step 5.5   Phase 2
              |
Step 5.7   Review
              |
Step 5.6   Combined-tree verification
              |
           Integration
              |
           Phase 3
              |
           Completion
```

When the merge queue applies, create Phase 3 as a documentation commit after integration.

Follow the applicable integration procedure for that commit.

In both sequences, release dependent work only when the authoritative register confirms completion.

Follow [Integration and completion](STANDING-RULES.md#integration-and-completion).

### Lite project exceptions

Only projects with the `lite` profile can combine commits under these rules. The slice lane does not grant or remove this permission.

<a id="combine-phase-1-with-the-first-phase-2-commit"></a>

Keep Phase 1 separate for new work. See [Earlier combined commits](MIGRATION.md#earlier-combined-commits) for existing work.

#### Combine Phase 3 with the last green step

Investigations have no green step. For an implementation slice, combine these commits only when both conditions apply:

- Refactoring produces no changes.
- Phase 3 precedes integration.

If the work branch needs an update merge before Step 5.6, commit the verified last green step separately in Phase 2 before the merge. Keep Phase 3 separate. Do not discard pending changes.

Otherwise, complete Step 5.6 and Step 5.7 on the uncommitted final tree before creating the combined commit. Repeat the applicable checks after corrections.

Include:

- The last green-step changes.
- Review corrections.
- The final slice spec.
- The required evidence and status register updates.

Use the following trailer:

```text
Phase: 3
```

Do not use this combination when the merge queue applies.

Combining commits does not remove any required approval, verification or review.

### Commit identification and evidence

Include the applicable trailers in each slice commit.

```text
Slice: <id>
Phase: <phase>
```

Use one of the following phase values:

- `1`
- `2`
- `3`
- `integration`

For a batch closure commit, include one `Slice:` trailer for each applicable slice.

When Rule Z7 applies:

- Record `base` in `evidence.commits`.
- Use the Git history to identify the phase commits.
- Do not add phase commit identifiers to the register after the commit.

Follow [Rules Z1–Z7](ZAFIR-PROFILE.md#rules-z1z7).

For registers without Z7, follow [Registers without Z7](MIGRATION.md#registers-without-z7).

Do not rebase, squash or cherry-pick slice commits during integration.

These operations can invalidate the recorded commit identifiers.
