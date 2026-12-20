# Planning — Steps 1–4

Start at [Step 0](SKILL.md#step-0--apply-this-skill). Use [Terms](TERMS.md#terms) for the process vocabulary.

Follow these rules throughout planning:

- Check project sources for facts. Reuse explicit answers that still apply to this request.
- Group independent questions within each step. Ask dependent questions after you record the answers they require.
- Keep [decision authority](ROLES.md#decision-authority) unchanged. Never treat information or silence as approval.

- Use [SPEC-LAYOUT.md](SPEC-LAYOUT.md) for document paths and contents. Follow [STATUS-REGISTER.md](STATUS-REGISTER.md) for register updates.
- Apply [Lite project](SHORT-PATHS.md#lite-project) as soon as the user selects `lite`, including a provisional selection.
- For each [specification approval](SPEC-LAYOUT.md#specification-approval), identify the Markdown file by path and version.
- Generate or update [HTML presentations](SPEC-LAYOUT.md#html-presentations) only on explicit user request. Provide both paths. The user approves the Markdown.
- Include applicable wiki changes in each commit. If the project has no wiki, record decisions in their designated documents. Do not create a wiki automatically.

## Step 1 — Governing context check

**Entry**

Perform this check before brainstorming a new project, feature or extension. Include work on existing projects.

**Procedure**

1. Check project-wide rules and user-provided sources. Use the known [impact](CLASSIFICATION.md#trace-the-impact) to select relevant repository documents, code and wiki pages. Follow [Governing context](GOVERNING-CONTEXT.md#governing-context).
2. Check whether the user has confirmed which additional sources or constraints apply, if any. Reuse explicit answers that still cover this work, including project-wide answers. Ask about any uncovered scope. Do not assume a list of examples is complete.
3. List the applicable sources and the references to include in `brainstorm.md`.
4. Identify which rules, decisions or checks require each missing source. Treat a reference as optional only when none requires it and you can verify the work without it.
5. Ask for missing required sources or their locations. Group independent questions from actions 2 and 5. If the project uses `docs/wiki/raw/`, the user can add the files there.

If a required source is missing, stop the affected work. Continue independent work when permitted. Follow [Missing information](GOVERNING-CONTEXT.md#missing-information).

**Exit**

The list identifies the available inputs and any missing information. Do not create a commit in Step 1.

## Step 2 — Brainstorm

**Entry**

Complete Step 1 first. Brainstorm each new project and each non-trivial feature. Do not plan slices directly from a request.

**Procedure**

1. For an existing project, inspect the repository instructions, specifications, code and documentation. Record the existing architecture and compatibility constraints.
2. At the first iteration, create the register from the template if necessary. Create the feature row and `brainstorm.md` if they do not already exist.
3. For a `lite` project, use the project brainstorm. Add a section for each later addition involving create, read, update or delete operations unless the user requests a separate feature.
4. Summarise the objective, beneficiaries, expected value, success criteria and exclusions. State your assumptions. Compare the expected value with the cost. Challenge unnecessary complexity. Present alternatives when they could affect a decision.
5. Use the request and the sources from Step 1 to resolve factual questions. Ask the user only about remaining gaps, conflicts or decisions that require user input. If the requirements are clear, prepare the document for approval without an interview.
6. Before the next round or approval, update `brainstorm.md`. Summarise changes to requirements, decisions and their reasons. Preserve earlier decisions and explain what changed. Keep the required [evidence](STANDING-RULES.md#non-reproducible-evidence). Do not repeat answers that add no information.
7. If you cannot update the document, stop the interview and do not request approval. Otherwise, repeat actions 4 to 6 only while requirements remain unclear.

Keep the summary, scope boundaries, constraints, principles, applicable requirements, source references and wiki links in `brainstorm.md`. Include open questions and blockers until resolved.

**Project profile**

For a new project, recommend `full` or `lite` as soon as you have enough information. Explain why. Record the user's provisional choice. Confirm it at Step 3.1.

For an existing project, retain its approved profile. If the profile is missing, follow [Existing projects](SPEC-LAYOUT.md#existing-projects).

**Approval and exit**

Resolve the feature's [governing context assessment](ZAFIR-PROFILE.md#governing-context-assessment) before approval. Record the supporting references.

Obtain user approval for `brainstorm.md`. For a later Lite addition, obtain approval for the updated section before planning its slices. The approved Markdown defines the feature requirements.

**Commit**

On approval, update the feature row. Commit the brainstorm, the register, any requested presentation and the applicable wiki pages.

## Step 3 — Design and architecture

**Entry**

Start with the approved brainstorm. Define the [project architecture before the feature design](SPEC-LAYOUT.md#architecture-vs-feature-design). Never defer the architecture.

### 3.1 Project architecture (`docs/specs/architecture.md`)

**New project**

Create `architecture.md` for the first feature. Ask about technical, organisational, performance and regulatory constraints. Identify principles and binding technology choices. Ask the user to confirm or change the provisional profile.

**Existing project**

Compare the approved requirements with the [architecture change criteria](SPEC-LAYOUT.md#architecture-changes). Keep feature-specific details in the feature design or slice spec. Follow [decision authority](ROLES.md#decision-authority) for technical choices within the approved architecture.

If the approved brainstorm requires a change to the approved architecture, explain why. Resolve any open questions about constraints.
Follow [Architecture changes](SPEC-LAYOUT.md#architecture-changes). Submit the updated document for approval by path and version.
Skip the preliminary question about reviewing the architecture. Honour any request for a wider review.

If the approved architecture is unchanged, verify the [recorded approval](SPEC-LAYOUT.md#approval-verification), the profile and the style. Check consistency with the approved brainstorm and the governing context. If all checks pass, reuse the approval and tell the user which version applies. Ask no preliminary question. Honour any request for a wider review.

Confirm missing profile or style information under [Existing projects](SPEC-LAYOUT.md#existing-projects). If there is no approved baseline, ask whether to review or retain the existing architecture unless the user has already decided. If you cannot verify an approval, request it again.

- If the user requests a review, follow the new project questions. Create or update the architecture document. Preserve previous decisions.
- If the user retains the architecture, use the existing code as the baseline. Preserve the approved architecture.
- If the user retains the existing architecture and no document exists, record the observed stack, modules, seams and constraints. Label the record `observed baseline, not decided`. Ask the user to confirm the proposed profile and observed style. If no style is evident, recommend `none`.

**Both cases**

1. Follow the [architecture recommendation](ARCHITECTURE-GUIDELINE.md). Present it once per project unless the user has selected a style, selected `none` or retained the existing architecture. Explain why it fits or does not fit.
2. Record the profile and architecture style in the document header. Record an adopted style in `Decisions`.
3. Record the technology stack and constraints. In `full` projects, keep a small module map. Update it when it no longer matches the approved structure or public interfaces. Lite projects do not require this map.
4. Place seams at modules that expose substantial behaviour through small interfaces.
5. Resolve unclear domain terms with the user. Record the agreed terms in `CONTEXT.md`.
6. Define shared [cross-cutting conventions](SPEC-LAYOUT.md#cross-cutting-conventions) once, before planning slices.

For an [architecture change](SPEC-LAYOUT.md#architecture-changes), apply [Z2](ZAFIR-PROFILE.md#z2--pending-architecture-changes). Record the change in `Decisions`. If another feature already has a pending change, record the reason for waiting and wait for its resolution.

**Approval and exit**

Follow [Changes and approval](SPEC-LAYOUT.md#changes-and-approval) for the initial architecture and subsequent edits. Confirm that the architecture is consistent with the approved brainstorm.

**Commit**

On approval, update the feature's architecture state and record the required notes. Check the architecture, register, applicable wiki pages, `CONTEXT.md` and any requested presentation. Include `CONTEXT-MAP.md` when the selected style uses it.

Commit all Step 3.1 changes. If you verified an existing approval and no Step 3.1 changes remain, proceed to Step 3.2 without an empty commit.

#### Default deferral in the architecture commit

You may include the [design deferral](SPEC-LAYOUT.md#design-deferral) in the Step 3.1 commit only when all these conditions hold:

- The confirmed project profile is `lite` and the [default applies](SPEC-LAYOUT.md#design-deferral). No design decision or user request conflicts with it.
- The architecture is approved and consistent with the brainstorm.
- Step 3.1 already requires a commit. You can record the deferral immediately without delaying that commit.

Record both decisions and their dates in the [register](STATUS-REGISTER.md#steps-31-and-32--feature). Include any applicable wiki changes. Keep existing commits unchanged.

### 3.2 Feature design (`docs/specs/<feature-slug>/design.md`)

Use the approved requirements, architecture and known impact to apply the [design deferral rules](SPEC-LAYOUT.md#design-deferral). Do not wait for slice classification in Step 4.

If the design requires an architecture change, return to Step 3.1. After approval, update the design references.

Unless deferred, prepare the [feature design](SPEC-LAYOUT.md#feature-design). Explain how the modules work together and why the chosen approach meets the requirements. Leave implementation details that do not affect the plan to the slice specifications.

Revise the design until the user approves it or the applicable deferral rule takes effect.

**Exit and commit**

If Step 3.1 recorded the default deferral, verify that it still applies and that the record is complete. If both checks pass and no changes remain, proceed to Step 4 without another commit. If the decision changed, preserve the previous record and follow the applicable rule above.

On approval, set `design.state` to `approved`. On approval or deferral, commit the register and applicable wiki changes. Include the design and any requested presentation when available.

## Step 4 — Plan: cut into slices

**Entry**

Check all three conditions. If a condition fails, return to the indicated step.

| Required result | Return to |
|---|---|
| The user approved the brainstorm. | Step 2 |
| The approved architecture includes the profile, stack and constraints. It is consistent with the brainstorm. | Step 3.1 |
| The user approved the design or the deferral is recorded. | Step 3.2 |

**Procedure**

Read [Slice discipline](SLICE-DISCIPLINE.md). Derive slices only from approved specifications. If a missing design decision prevents you from defining a slice or its dependencies, return to Step 3.2 for the affected work. You can still plan an investigation supported by the approved sources.

For a question that could invalidate the plan, consider the [investigation procedure](SLICE-DISCIPLINE.md#investigations).

Use one implementation slice when one end-to-end behaviour covers the approved scope and no [splitting rule](SLICE-DISCIPLINE.md#lane-size-and-splitting) requires more. The initial specifications and register form the Step 4 plan. No separate plan file is required.

1. Create a numbered specification for each slice in `docs/specs/<feature-slug>/slices/`. Use the [initial specification](SPEC-LAYOUT.md#step-4--initial-specification) requirements. Include the lane and the envelope forecast.
2. For a dependency chain, identify the owner of each shared field and path.
3. Recommend an order and explain the reasons. The user decides the priority and binding constraints. Check the [single-slice rule](#single-slice-rule) before requesting agreement.
4. Check the [concurrency decision](CONCURRENCY.md#prerequisites) and its scope. Use sequential execution by default. Ask for authorisation only when you propose concurrent work that meets the other prerequisites and no decision covers it. Group eligible slices in one request. Keep execution sequential until the user explicitly authorises it to run concurrently. Record the decision before enabling concurrent execution.
5. In one register note, record the recommendation, reasons, lanes, applicable project authorisation and the user decision or the basis for applying the single-slice rule.
6. [Register each slice and investigation](STATUS-REGISTER.md#how-the-process-writes-the-register) in the agreed order. For a single slice without a priority decision, preserve the existing order. Validate each row.

Apply [Z1 and Z6](ZAFIR-PROFILE.md#rules-z1z7) separately.

| Field or decision | Rule |
|---|---|
| Table order | Show the agreed priority. |
| `dependsOn` | Record actual dependencies and binding constraints. Do not add artificial predecessor or join dependencies. |
| `plannedFiles` | List expected paths. Use `[]` if the paths are unknown. |
| `parallelAllowed` | Keep it false unless the user authorised concurrent execution and the paths satisfy Z6. |
| Admission | The integrator checks [admission](CONCURRENCY.md#admission) before execution. Permission alone does not authorise a start. |

### Single-slice rule

For the initial plan only, skip the separate request for plan agreement when all conditions hold:

- One implementation slice covers the entire approved scope. There is no investigation, dependency or placeholder.
- Execution is sequential. No priority changes and no user decision remains about scope, order or constraints.
- Neither the user nor the project requires a separate plan approval.

Tell the user how the slice covers the approved scope. Cite the approved requirements in the register note. Do not claim that the user approved the plan. Keep the spec proposed until explicit [slice approval](PREPARATION.md#obtain-approval) at Step 5.4. For all other plans and revisions, obtain user agreement. If a condition later fails, stop the affected work and revise the plan before continuing.

### Exit and commit

Confirm that every initial specification exists and every row passed validation. Verify user agreement or the recorded basis for the single-slice rule.

Commit the slice specifications, register and planning wiki changes.

For a later revision, use the same commit procedure. Include only changed planning documents and register updates. When slices run on branches, the integrator commits the revision.

Continue with [Preparation](PREPARATION.md) or the applicable [short path](SHORT-PATHS.md).
