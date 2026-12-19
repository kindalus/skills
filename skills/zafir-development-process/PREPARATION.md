# Preparation — Steps 5.1–5.4

Use this procedure after [planning](PLANNING.md#step-4--plan-cut-into-slices). Follow [SKILL.md](SKILL.md) and use the definitions in [Terms](TERMS.md#terms).

Prepare the slice spec for approval. Run existing tests as needed. You may create a technical test solely to check the environment. Wait until Step 5.5 to write behaviour tests or implement slice behaviour.

## Proportionality

Apply the [requirements for the selected lane](CLASSIFICATION.md#preparation-requirements). Complete each required activity. Do not require activities from another lane.

| Activity | Lite | Local | Transversal |
|---|---|---|---|
| Acceptance scenarios | Required | Required | Required |
| Feasibility design | One line per scenario | Per scenario | Per scenario |
| [Impact map](#impact-map) | None | Short | Full |
| [Delivery package](#delivery-package) if another person or agent prepared the slice | None | Items 1, 4 and 5 | All items |
| Independent pre-mortem | None | None | Required |

In a `lite` project, use Lite even for the first slice of a dependency chain. In a `full` project, the first slice of a chain is Transversal.

For a refactor, bug fix or trivial change, use the applicable [short path](SHORT-PATHS.md).

## Decision round

Use one decision round each for preparation, admission, execution and integration. For Lite, ask questions during preparation only if a decision is needed.

- Group all open questions for which the prerequisites are settled.
- For each question, present the options, their consequences and your recommendation.
- Outside the round, interrupt the user only when a decision blocks current work.
- Explain and record technical choices that concern only how to implement an agreed requirement. The user can reverse these choices.
- When the same type of decision occurs for the third time, propose authorisation for that class of changes. If approved, record it as a [pre-authorised class](IMPLEMENTATION.md#mechanical-amendment-classes).

Report conflicting instructions. Apply [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions). If the conflict remains unresolved, wait for a user decision on the affected work.

## Just-in-time and freshness

### When to prepare a slice

Check direct and indirect dependencies. If a dependency is in execution, wait until it completes Phase 3 or is integrated. Prepare the dependent slice on the integration branch as it stands at that time. Independent slices can proceed.

This timing rule applies only to preparation. Before execution, the authoritative register must confirm that each dependency is `done`. A provisional result cannot release dependent work.

### Freshness check at admission

Do not repeat this check while the approved spec waits for admission.

At admission, compare the current integration branch with the approval commit. If Phase 1 shares the first Phase 2 commit, compare with `base`.

Check the changes against the envelope. For `full`, also check the impact map. For `lite`, also check the acceptance scenarios and approved seams.

Apply the first matching action below. If several changes require an amendment, address them together.

| Effect | Action |
|---|---|
| The change affects the architecture. | Return to [Step 3.1](SPEC-LAYOUT.md#architecture-changes). Then reassess the affected spec. |
| The change affects scope, expected behaviour, a success condition, an approved scenario or a contract. | Identify all affected consumers. Record how to handle each one. Submit one amendment through Step 5.4. |
| Only the impact map needs an update. | Update the map. No new approval is required. |
| The change has no effect on the approved work or the map. | Record the check result. |

Start implementation only when the check passes and all other [admission requirements](CONCURRENCY.md#admission) hold.

## 5.1 Pick or create the slice

1. Locate the slice spec in `docs/specs/<feature-slug>/slices/` and the corresponding register row.
2. If no approved brainstorm covers the behaviour, return to [Step 1](PLANNING.md#step-1--governing-context-check).
3. For a new slice within an approved plan, follow [Step 4](PLANNING.md#step-4--plan-cut-into-slices), including its commit procedure.
4. Confirm the [lane](CLASSIFICATION.md#slice-classification) and check `specifiable.value` before refinement.

Continue when the slice is registered, within the approved scope and ready for specification. Selecting an existing slice requires no commit.

## 5.2 Refine and stress-test the slice

1. Review the brainstorm, architecture, applicable design and earlier slices. List settled decisions. Do not ask the user to make them again.
2. Check the repository for facts you can establish yourself.
3. Use the [decision round](#decision-round) for unresolved product requirements, risks and decisions that are difficult to reverse.
4. Check the decisions against the [governing context](GOVERNING-CONTEXT.md). Record durable deliberations in the project wiki and link them from the spec. Without a wiki, use the designated decision document.
5. Resolve `assessments.governingContext` and record the supporting references.

If a required source is missing, mark the assessment as `blocked`. If a required decision remains open or another gap prevents specification, set `spec.state` to `blocked`. Identify each blocker in the affected object's `qualifier`. Record how to remove the blocker in `nextAction`. Update readiness and explain each negative result in `reason`. Stop the affected work until the blocker is resolved.

If no gaps remain, record `no open decisions` in the refined spec. Include the preparation documents in Phase 1.

A Lite slice with no open decisions can proceed directly to Step 5.4. Resolve its governing context before approval.

## 5.3 Keep documentation in sync

Apply these rules throughout Step 5, including when a Lite slice proceeds directly to Step 5.4.

- When a slice changes state, update its spec and [register row](STATUS-REGISTER.md#how-the-process-writes-the-register). Commit both in the phase that caused the change.
- Preserve the scope of an implemented slice. Plan new behaviour in a future slice.
- Record an in-scope [derived scenario](SPEC-LAYOUT.md#derived-scenarios) in the spec. It does not change the approved scope.

## 5.4 Agree the seams, then define the acceptance scenarios

### Prepare the specification

1. Prepare the [impact map](#impact-map) when the lane requires it.
2. List the public interfaces where each behaviour can be observed. Explain each choice. Reuse tested seams without asking when the approved use remains unchanged.
3. If the choice is unsettled, ask only about new, public-facing or uncertain seams or those crossing module or context boundaries. For new interfaces or changed public contracts between modules or contexts, return to Step 3.1. Reusing an approved interface alone does not require that return.
4. Derive one acceptance scenario for each observable behaviour from the success conditions. Use Given, When and Then with concrete values.
5. Give each governing requirement that specifies behaviour its own scenario. Include applicable legal, security, data integrity and domain requirements and prior decisions.
6. List the behaviours each planned contract test suite must verify.
7. Describe how to test each scenario before implementation. Identify seams, ports, execution order, fixtures, applicable guards and environment requirements. For Lite, use one line per scenario.
8. Resolve conflicts with guards, constraints or process rules before approval. Never weaken a guard to make a scenario feasible.
9. Apply [Lane, size and splitting](SLICE-DISCIPLINE.md#lane-size-and-splitting) before approval. Prepare the [delivery package](#delivery-package) when required.
10. For every Transversal slice, obtain the independent pre-mortem described in [Delivery package](#delivery-package), item 7, even without a handover.

### Obtain approval

Confirm that each success condition and each behavioural requirement has a feasible scenario at a listed seam. Resolve outstanding blockers before approval.

Follow [Slice approval](SPEC-LAYOUT.md#slice-approval). Present the Markdown path and version, even when all seams are reused. Identify open decisions, options, consequences and recommendations.

Group slices ready in the same round. The user can approve all, some or none. Record each approval separately in the spec and register. Preserve the approved path, version identifier and date. Joint approval does not authorise concurrent execution.

On resumption, [verify the recorded approval](SPEC-LAYOUT.md#approval-verification). Reuse it only if it covers the current content. If coverage is uncertain or [reapproval is required](SPEC-LAYOUT.md#changes-and-reapproval), present the applicable version again.

After explicit approval, apply the [Step 5.4 register updates](STATUS-REGISTER.md#steps-52-and-54--preparation).

### Phase 1 commit

If the Slice Lead is not the integrator, the Slice Lead gives the approved files to the integrator.

Include the approved spec, register updates, applicable wiki pages and any terms added to `CONTEXT.md`. Include the renderer if the project adopted it during this phase.

Generate HTML only on request. Apply the [presentation commit rules](SPEC-LAYOUT.md#commit-rules). For Lite, exclude the presentation from approval and the Phase 1 commit even when requested.

Normally, the integrator creates the Phase 1 commit on the integration branch, between integrations. Do not run this commit and an integration at the same time. This commit is the slice's `base`.

For Lite, combine Phase 1 with the first Phase 2 commit only if the authoritative register already permits implementation. Otherwise, keep the commits separate. For a [combined commit](SPEC-LAYOUT.md#combine-phase-1-with-the-first-phase-2-commit), use the slice branch and set `base` to the parent commit. All admission requirements still apply.

## Impact map

Use a call graph or an exhaustive literal search. For database objects, also inspect the catalogue of the actual migrated database. Reading the source alone is insufficient.

For each point, record:

- Its `file:line` reference.
- Its classification. Identify a required change, a consumer to adapt, an unaffected item or work for another slice.
- The supporting scenario, guard or existing test.

State the limits of the tools. Consider reflection, dynamic SQL, generated code and external consumers.

**Short map.** Include callers of affected signatures, tests, fakes, guards and database objects for affected tables.

**Full map.** Cover all of the following:

- Direct and indirect callers of affected signatures and seams.
- Tests, fakes, stubs and fixtures.
- Guards and pinned hashes, expressions, text and counts.
- Database defaults, triggers, functions, constraints and lock order.
- Effects on time, roles, auditing, events and tenancy. Classify each effect against approved behaviour and project conventions.
- Conflicts with slices already prepared or in execution.
- Test environment requirements, including the toolchain, images, ports and browser.

Complete the map before Step 5.5. Use the RED results to confirm it.

## Delivery package

If the implementer prepared the slice, no package is required. Otherwise, use items 1, 4 and 5 for Local and all seven items for Transversal. Lite never requires a package.

1. **Action for each map point.** Connect the consumer and cite the applicable spec rule, leave it unchanged, assign it to a named slice or refer it for migration or amendment. Leave no action undecided.
2. **Shared conventions.** Cite `architecture.md`. If a convention is missing, return to Step 3.1 and define it once.
3. **Ownership.** Identify the owner of each shared field and path before the first slice of the chain or feature starts.
4. **Additional pre-authorised classes.** List each class beyond M1–M3 exactly or cite the project decision and its limits. List all exceptions together.
5. **Environment check.** Run a minimal test in the actual environment. Check the toolchain, images, permissions, fixtures, ports and browser as applicable. Use an existing test or create a technical test solely for this check. Correct failures before handover.
6. **Guard plan.** Identify each affected guard. Describe the M2 change or how to strengthen the guard. Obtain approval with the spec.
7. **Independent pre-mortem.** Before approval, ask a [reviewer](ROLES.md#roles) who neither prepared nor directed the specification to examine it. Check for impossible scenarios, map points without actions, conflicts and missing fixtures, resources or change classes.
