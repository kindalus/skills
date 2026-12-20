# Preparation — Steps 5.1–5.4

Use this procedure after [planning](PLANNING.md#step-4--plan-cut-into-slices). Follow [SKILL.md](SKILL.md) and use the definitions in [Terms](TERMS.md#terms).

Prepare the slice spec for approval. Run existing tests as needed. For implementation slices, you may create a technical test solely to check the environment. For investigations, use only existing commands and tests. Wait until Step 5.5 to write behaviour tests or implement slice behaviour.

## Proportionality

Complete the activities required for the [selected lane](CLASSIFICATION.md#slice-classification). Do not impose activities from another lane.

For an [investigation](SLICE-DISCIPLINE.md#investigations), replace acceptance scenarios and feasibility designs with completion criteria and verification methods. Keep the other requirements.

| Activity | Lite | Local | Transversal |
|---|---|---|---|
| Acceptance scenarios | Required | Required | Required |
| Feasibility design | One line per scenario | Per scenario | Per scenario |
| [Impact map](#impact-map) | None | Short | Full |
| [Delivery package](#delivery-package) if another person or agent prepared the slice | None | Items 1, 4 and 5 | All items |
| Independent pre-mortem | None | None | Required |

Confirm the [lane](CLASSIFICATION.md#classification-confirmation) from the impact and risk. A slice that starts a dependency chain is Transversal in either project profile.

For a refactor, bug fix or trivial change, use the applicable [short path](SHORT-PATHS.md).

## Decision round

During preparation, admission, execution and integration, hold one decision round per activity only if a user decision is needed. If no decision is pending, continue without asking for confirmation. Obtain all required approvals at the specified steps.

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

At admission, compare the current integration branch with the Phase 1 approval commit.

Check the changes against the envelope. For Local and Transversal, also check the impact map. For Lite implementation slices, check the approved scenarios and seams. For investigations in any lane, check the approved criteria and method.

Reassess the [lane](CLASSIFICATION.md#classification-confirmation) if the impact or risk has changed. Apply the first matching action below. If several changes require an amendment, address them together.

| Effect | Action |
|---|---|
| The change affects the architecture. | Return to [Step 3.1](SPEC-LAYOUT.md#architecture-changes). Then reassess the affected spec. |
| The change affects scope, expected behaviour, a success condition, an approved scenario or a contract. | Identify all affected consumers and dependencies. Record how to handle each one. Submit one amendment through Step 5.4. |
| Only the impact map needs an update. | Update the map. No new approval is required. |
| The change has no effect on the approved work or the map. | Record the check result. |

Start implementation only when the check passes and all other [admission requirements](CONCURRENCY.md#admission) hold.

## 5.1 Pick or create the slice

For preparation, check the requested slice or investigation. If none was requested, select the first item ready for preparation in register order for this feature. Check [preparation timing](#when-to-prepare-a-slice), binding constraints and current ownership. Do not duplicate work or substitute another item for a blocked request.

1. Locate the slice spec in `docs/specs/<feature-slug>/slices/` and the corresponding register row.
2. If no approved brainstorm covers the behaviour, return to [Step 1](PLANNING.md#step-1--governing-context-check).
3. For a new slice within the approved scope, follow [Step 4](PLANNING.md#step-4--plan-cut-into-slices), including its commit procedure.
4. Check [specification readiness](REGISTER-SCHEMA.md#specification-readiness) in the authoritative register. If `specifiable.value` is false, check the reason and `nextAction`. Do not refine the item. For an approved spec, follow the [resume procedure](SKILL.md#04-determine-the-resume-point).
5. [Confirm the lane](CLASSIFICATION.md#classification-confirmation) before refinement.

Continue directly to Step 5.2 only when the item is registered, within the approved scope and ready for specification. Selection alone requires no user confirmation or commit. It does not grant [admission](CONCURRENCY.md#admission) or change execution priority.

## 5.2 Refine and stress-test the slice

1. Review the brainstorm, architecture, applicable design and earlier slices. Check that the referenced decisions still apply. Reuse existing references. Record only missing references and new decisions. Do not reopen settled decisions without new evidence.
2. Check the repository for facts you can establish yourself.
3. Apply [decision authority](ROLES.md#decision-authority). Resolve technical details within the approved scope. Use the [decision round](#decision-round) for unresolved requirements, risks or choices that need user input.
4. Check the decisions against the [governing context](GOVERNING-CONTEXT.md). Record durable deliberations in the project wiki and link them from the spec. Without a wiki, use the designated decision document.
5. Check the sources now. Resolve `assessments.governingContext` and record the supporting references by the [applicable deadline](ZAFIR-PROFILE.md#governing-context-assessment).

For an investigation, keep the question open. The decision the investigation must produce is a result. It does not block preparation. A decision needed to define the scope or method is a prerequisite.

If a required source is missing, mark the assessment as `blocked`. If a decision needed for preparation remains open or another gap prevents specification, set `spec.state` to `blocked`. Identify each blocker in the affected object's `qualifier`. Record how to remove the blocker in `nextAction`. Update readiness and explain each negative result in `reason`. Stop the affected work until the blocker is resolved.

When no preparation decisions or blockers remain, continue to Step 5.4 without another user decision round. Keep all [lane requirements](#proportionality). Apply Step 5.3 throughout preparation. Include the preparation documents in Phase 1.

Only after confirming that no preparation gaps remain, add a statement if the project or the active workflow requires one. Use `no open decisions` for an implementation slice or `no open decisions about the method or scope` for an investigation. Never infer readiness from the absence of a blocker note.

## 5.3 Keep documentation in sync

Apply these rules whenever information changes during Step 5 in any lane. Step 5.3 requires no separate pause or commit.

- Record each state transition in the [register](STATUS-REGISTER.md#how-the-process-writes-the-register) in the commit that changes the state.
- Update the spec when its content changes or the procedure requires a record there. If only the execution state changes and the spec remains accurate and complete, leave it unchanged.
- Keep [shared information](SPEC-LAYOUT.md#consistency-with-the-status-register) consistent. When both records change, commit them together. Follow the applicable phase and evidence requirements.
- Preserve the scope of an implemented slice. Plan new behaviour in a future slice.
- Record an in-scope [derived scenario](SPEC-LAYOUT.md#derived-scenarios) in the spec. It does not change the approved scope.

## 5.4 Agree the seams, then define the acceptance scenarios

### Prepare the specification

For an investigation, replace items 2–7 with the method and evidence requirements in the [investigation procedure](SLICE-DISCIPLINE.md#investigations). Keep items 1 and 8–10.

1. Prepare the [impact map](#impact-map) when the lane requires it.
2. List the public interfaces where each behaviour can be observed. Explain each choice once or cite the applicable reason. Reuse tested seams without asking when the approved use remains unchanged.
3. For new interfaces or changed public contracts between modules or contexts, return to Step 3.1. For other unsettled choices, apply [decision authority](ROLES.md#decision-authority). Ask the user only when the choice requires their decision. Explain the observable effect and the options.
4. Cover each distinct observable behaviour with an acceptance scenario. Use Given, When and Then with concrete values. Group equivalent examples. Keep separate scenarios when conditions, outcomes, side effects or required evidence differ materially.
5. Link each governing requirement that specifies behaviour to its scenario. Include applicable legal, security, data integrity and domain requirements and prior decisions. If a scenario already demonstrates that requirement, cite it instead of duplicating it. Preserve [causal proof](IMPLEMENTATION.md#stage-3--turn-the-tests-green-one-at-a-time) for each fact.
6. List the behaviours each planned contract test suite must verify.
7. Show how to test each scenario. Identify seams, ports, test execution order, fixtures, applicable guards and environment requirements. Describe shared setup once. Reference it from each applicable scenario and state any differences. For Lite, use one line per scenario. Plan implementation tasks at Step 5.5.
8. Resolve conflicts with guards, constraints or process rules before approval. Never weaken a guard to make a scenario feasible.
9. Apply [Lane, size and splitting](SLICE-DISCIPLINE.md#lane-size-and-splitting) before approval. Prepare the [delivery package](#delivery-package) when required.
10. For every Transversal slice, obtain the independent pre-mortem described in [Delivery package](#delivery-package), item 7, even without a handover.

### Obtain approval

For an investigation, confirm that each completion criterion has a feasible verification method. Approval covers the investigation plan. Obtain any required approval of the [result](SLICE-DISCIPLINE.md#establish-the-result) before closure. For an implementation slice, confirm that each success condition and each behavioural requirement has a feasible scenario at a listed seam. Resolve outstanding blockers before approval.

Follow [Slice approval](SPEC-LAYOUT.md#slice-approval). Present the Markdown path and version, even when all seams are reused. Highlight the scope, exclusions and expected outcomes in the approval request. Reuse an existing summary if it still applies. For an investigation, summarise the question and completion criteria. Identify open decisions, options, consequences and recommendations. Approval applies to the identified specification.

Group slices ready in the same round. The user can approve all, some or none. Record each approval separately in the spec and register. Preserve the approved path, version identifier and date. Joint approval does not authorise concurrent execution.

On resumption, [verify the recorded approval](SPEC-LAYOUT.md#approval-verification). Reuse it only if it covers the current content. If coverage is uncertain or [reapproval is required](SPEC-LAYOUT.md#changes-and-reapproval), present the applicable version again.

After explicit approval, apply the [Step 5.4 register updates](STATUS-REGISTER.md#steps-52-and-54--preparation).

### Phase 1 commit

If the Slice Lead is not the integrator, the Slice Lead gives the approved files to the integrator.

Include the approved spec, register updates, applicable wiki pages and any terms added to `CONTEXT.md`. Include the renderer if the project adopted it during this phase.

Generate HTML only on request. Apply the [presentation commit rules](SPEC-LAYOUT.md#commit-rules). For projects with the `lite` profile, exclude the presentation from approval and the Phase 1 commit even when requested.

The integrator creates a separate Phase 1 commit on the integration branch between integrations. This commit is the slice's `base`. Apply all [admission requirements](CONCURRENCY.md#admission) before Step 5.5.

## Impact map

Include affected consumers and dependencies from the [impact check](CLASSIFICATION.md#trace-the-impact). Use a call graph or an exhaustive literal search. For database objects, also inspect the catalogue of the actual migrated database. Reading the source alone is insufficient.

For each point, record:

- Its `file:line` reference.
- Its classification. Identify a required change, a consumer to adapt, an unaffected item or work for another slice.
- The supporting scenario, guard or existing test. For investigations, cite the applicable criterion and source.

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

Complete the map before Step 5.5. For implementation slices, confirm the map with the RED results. For investigations, check the map against the findings and evidence from the approved method.

## Delivery package

Use the [preparation table](#proportionality) to select the required items. For a Transversal slice, complete item 7 even when no handover is required.

1. **Action for each map point.** Connect the consumer and cite the applicable spec rule, leave it unchanged, assign it to a named slice or refer it for migration or amendment. Leave no action undecided.
2. **Shared conventions.** Cite `architecture.md`. If a convention is missing, return to Step 3.1 and define it once.
3. **Ownership.** Identify the owner of each shared field and path before the first slice of the chain or feature starts.
4. **Additional pre-authorised classes.** List each class beyond M1–M3 exactly or cite the project decision and its limits. List all exceptions together.
5. **Environment check.** Run a minimal test in the actual environment. Check the toolchain, images, permissions, fixtures, ports and browser as applicable. Use an existing test. Only for implementation slices, you may create a technical test solely for this check. If an investigation needs a new test, follow the [investigation procedure](SLICE-DISCIPLINE.md#investigations). Correct failures before handover.
6. **Guard plan.** Identify each affected guard. Describe the M2 change or how to strengthen the guard. Obtain approval with the spec.
7. **Independent pre-mortem.** Before approval, ask a [reviewer](ROLES.md#roles) who neither prepared nor directed the specification to examine it. Check for impossible scenarios, map points without actions, conflicts and missing fixtures, resources or change classes.
