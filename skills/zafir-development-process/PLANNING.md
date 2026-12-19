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

1. Check the repository and the relevant wiki pages, if available. Follow [Governing context](GOVERNING-CONTEXT.md#governing-context).
2. Ask whether other sources or constraints apply unless the user has already answered for this work.
3. List the applicable sources and the references to include in `brainstorm.md`.
4. Identify missing sources and the decisions or work that depend on them.
5. Ask the user for the missing files or their location. If the project uses `docs/wiki/raw/`, the user can add the files there.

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
4. Restate the idea. Summarise the intended beneficiaries, success measures and exclusions. Ask about missing or unclear requirements. Suggest alternatives.
5. Group the answers. Compare the preferred approach with its expected cost, value and assumptions. Challenge unnecessary complexity.
6. Record each answer, synthesis, change of direction and decision as you receive it. Finish the record before the next round. If you cannot update the document, stop the interview.
7. Repeat the interview until the requirements are clear.

Keep the conclusions in `brainstorm.md`. Include the objective, user value, constraints, principles, non-goals and scope boundaries. Record the applicable requirements, source references, wiki links, decisions, open questions, blockers and iteration history.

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
3. Record the technology stack and constraints. In `full` projects, maintain a small module map as features are added. Lite projects do not require this map.
4. Place seams at modules that expose substantial behaviour through small interfaces.
5. Resolve unclear domain terms with the user. Record the agreed terms in `CONTEXT.md`.
6. Define shared [cross-cutting conventions](SPEC-LAYOUT.md#cross-cutting-conventions) once, before planning slices.

For an [architecture change](SPEC-LAYOUT.md#architecture-changes), apply [Z2](ZAFIR-PROFILE.md#z2--pending-architecture-changes). Record the change in `Decisions`. If another feature already has a pending change, record the reason for waiting and wait for its resolution.

**Approval and exit**

Obtain user approval for the initial architecture and every change to it. Reuse a verified approval for unchanged content. Confirm that the architecture is consistent with the approved brainstorm.

**Commit**

On approval, update the feature's architecture state and record the required notes. Check the architecture, register, applicable wiki pages, `CONTEXT.md` and any requested presentation. Include `CONTEXT-MAP.md` when the selected style uses it.

Commit all Step 3.1 changes. If you verified an existing approval and no Step 3.1 changes remain, proceed to Step 3.2 without an empty commit.

#### Default deferral in the architecture commit

You may include the [design deferral](SPEC-LAYOUT.md#design-deferral) in the Step 3.1 commit only when all these conditions hold:

- The confirmed project profile is `lite` and the default applies. No design decision or user request conflicts with it.
- The architecture is approved and consistent with the brainstorm.
- Step 3.1 already requires a commit. You can record the deferral immediately without delaying that commit.

Record both decisions and their dates in the [register](STATUS-REGISTER.md#steps-31-and-32--feature). Include any applicable wiki changes. Keep existing commits unchanged.

### 3.2 Feature design (`docs/specs/<feature-slug>/design.md`)

| Profile | When to defer the design |
|---|---|
| `full` | Only when the user explicitly requests or approves deferral. |
| `lite` | Defer by default. |

If you defer the design, follow the [design deferral rules](SPEC-LAYOUT.md#design-deferral).

Otherwise, prepare `design.md`:

1. Identify the modules and seams the feature uses, changes or creates.
2. Describe how the feature fits the architecture. Reference `architecture.md` without repeating its contents.
3. If the design requires an architecture change, return to Step 3.1. After approval, update the design references.
4. Explain each approved deviation and its reason.
5. Revise the design until the user approves it or the applicable deferral rule takes effect.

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

Read [Slice discipline](SLICE-DISCIPLINE.md). Derive slices only from approved specifications.

For a question that could invalidate the plan, consider the [investigation procedure](SLICE-DISCIPLINE.md#investigations).

1. Create a numbered specification for each slice in `docs/specs/<feature-slug>/slices/`. Use the [initial specification](SPEC-LAYOUT.md#step-4--initial-specification) requirements. Include the lane and the envelope forecast.
2. For a dependency chain, identify the owner of each shared field and path.
3. Recommend an order and explain the reasons. The user decides the priority and binding constraints.
4. Check the [concurrency decision](CONCURRENCY.md#prerequisites) and its scope. Use sequential execution by default. Ask for authorisation only when you propose concurrent work that meets the other prerequisites and no decision covers it. Group eligible slices in one request. Keep execution sequential until the user explicitly authorises it to run concurrently. Record the decision before enabling concurrent execution.
5. In one register note, record the recommendation, reasons, user decision, lanes and applicable project authorisation.
6. [Register each slice and investigation](STATUS-REGISTER.md#how-the-process-writes-the-register) in the agreed order. Validate each row.

Apply [Z1 and Z6](ZAFIR-PROFILE.md#rules-z1z7) separately.

| Field or decision | Rule |
|---|---|
| Table order | Show the agreed priority. |
| `dependsOn` | Record actual dependencies and binding constraints. Do not add artificial predecessor or join dependencies. |
| `plannedFiles` | List expected paths. Use `[]` if the paths are unknown. |
| `parallelAllowed` | Keep it false unless the user authorised concurrent execution and the paths satisfy Z6. |
| Admission | The integrator checks [admission](CONCURRENCY.md#admission) before execution. Permission alone does not authorise a start. |

**Exit and commit**

Confirm that every initial specification exists, the user agreed to the order and every row passed validation.

When the user agrees to the plan, commit the slice specifications, register and planning wiki changes.

For a later revision, use the same commit procedure. Include only changed planning documents and register updates. When slices run on branches, the integrator commits the revision.

Continue with [Preparation](PREPARATION.md) or the applicable [short path](SHORT-PATHS.md).
