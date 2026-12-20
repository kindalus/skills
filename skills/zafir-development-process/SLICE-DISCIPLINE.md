# Slice discipline

Read this procedure at [Step 4](PLANNING.md#step-4--plan-cut-into-slices) and [Step 5.5](IMPLEMENTATION.md#55-plan-write-the-slices-tests-then-implement-one-test-at-a-time). See [Terms](TERMS.md#terms) for the definitions of placeholder, seam and tier.

## Iterative and incremental, without exception

Build only what the current slice owns. Each implementation slice delivers one path of behaviour from start to finish.

For each dependency outside the slice's scope:

- If a working implementation is available, reuse it.
- If the dependency is unavailable, use a contract and a placeholder.

For an investigation slice, follow [Investigations](#investigations).

## Existing dependencies come first

Use each working dependency through its existing interface. Do not wrap it in a new contract or a placeholder. This restriction follows the principle of Surgical Changes.

If the scenarios cannot reach the dependency through a seam, return to Step 3 to resolve the design issue.

## Contracts and placeholders

Apply these rules when a dependency does not yet exist, is deferred or belongs to a system awaiting integration.

### Define the contract

Define the repository or port interface that the consumer needs. Include the security model from the first slice. Each use case must receive the acting principal.

If the project has a domain layer, declare the contract there. For the DDD event dispatcher, declare the interface in the application layer. See [DDD-lite](ARCHITECTURE-GUIDELINE.md#ddd-lite).

### Test before implementing behaviour

At Step 5.5, follow this sequence:

1. In Stage 2, declare new types or signatures if compilation requires them. Keep unimplemented operations fail-closed.
2. Write the complete contract test suite for each contract first. Include these tests in the slice's test battery.
3. Write acceptance tests against the contract. Keep them applicable when the implementation changes.
4. Run the complete battery and record the RED results before implementing behaviour.
5. In Stage 3, implement the simplest placeholder that runs the slice from start to finish. Make the contract tests pass first.

Run the same contract test suite against every implementation. Each implementation must pass it.

### Register and replace placeholders

Use a hardcoded response first when it suffices. Use an in-memory adapter or fixture when necessary. Put placeholders in infrastructure or test support. Never put them in the domain.

Record each placeholder in `placeholders.introduces` on the introducing slice's row. Include `name`, `standsInFor`, `livesAt`, `security` and `replacedBy`. Report a missing `replacedBy` as a finding. See [Placeholders](ZAFIR-PROFILE.md#placeholders).

Refine or replace a placeholder only when the approved slice scope includes that work.

In the replacement slice:

1. Run the contract test suite against the real adapter.
2. After the suite passes, delete the placeholder. Do not retain it alongside the real adapter.
3. Record its name in `placeholders.replaces` on the replacement slice's row.

### Security placeholders

Mark placeholders for identity, roles, permissions and tenancy as security placeholders.

A deployable build is any build that leaves development. This includes staging, demonstration, pilot and production builds.

Allow a security placeholder in a deployable build only when both conditions hold:

- The user explicitly authorised it and the decision is recorded.
- The build contains only test data.

Never allow a security placeholder in a deployable build with real data. No decision can override this restriction. Apply [Z4](ZAFIR-PROFILE.md#z4--security-placeholders) at feature closure.

## Slice ordering

Recommend the following order. Explain each departure from it.

| Priority | Tier | Scope |
|---|---|---|
| 1 | Business | Business rules and functionality. |
| 2 | Security | Identity, authentication, authorisation, session controls, tenancy enforcement and auditing. |
| 3 | Infrastructure | Real persistence, messaging, external integrations, deployment and observability. |

A rule stated independently by the business belongs to the business tier. For example, a customer can see only their own invoices.

Within each tier, order slices by dependency first. When dependencies permit a choice, give priority to the slice most likely to change the design.

The governing context can require an earlier start for a slice in any tier.

If an unknown could invalidate the plan, consider a [time-limited investigation](#investigations) in the applicable tier. Its result is a decision, a contract or a measured fact.

The user decides the default priority and binding constraints.

1. Record the recommendation, reasons, lanes and user decision in one register note. When the [single-slice rule](PLANNING.md#single-slice-rule) applies, record its basis instead of a user decision.
2. Use the register table order to show the agreed priority.
3. Record actual dependencies and binding execution constraints in `dependsOn`. Never add a dependency solely to express priority.

Follow [Z1](ZAFIR-PROFILE.md#z1--priority-and-dependencies).

## Investigations

Use this procedure for `kind = investigation`. Deliver only documentation and evidence. You may run existing commands and tests.

If you need to change code, tests, migrations or build inputs, stop that part of the work. Revise the plan with the user. Assign the change to an implementation slice before making it.

### Prepare the investigation

At Step 4, record the question, time limit, expected result and completion criteria in the numbered slice spec. Apply the usual lane, dependency and envelope rules.

At Steps 5.1–5.3, check scope, sources, obligations and impact. Keep the preparation and review requirements for the selected lane.

At Step 5.4, refine the completion criteria instead of writing acceptance scenarios. For each criterion, identify the source, method, tests and commands that can verify the answer. This replaces the feasibility design. No software seam is required. Obtain user approval for the Markdown spec. Record Phase 1 as usual.

### Establish the result

After admission, use the approved method as the Step 5.5 plan. Run the investigation within the time limit. Record the result, evidence and limitations in the spec. Link to the authoritative record when one exists.

| Result | Evidence required for completion |
|---|---|
| Decision | Record the selected option, rationale, decision maker and required approval. A recommendation awaiting approval remains open. |
| Contract | Document inputs, outputs, errors and constraints. Check the needs of the parties and obtain the required approvals. Return to Step 3.1 for new interfaces or changes to public contracts between modules or contexts. |
| Measured fact | Record the revision, environment, inputs, command, unit, value and limits on reproduction. If the question asks for a measurement, a value outside the target can still answer it. |

If time expires before you have an answer, record the findings and the remaining gaps. Record any blocker and the next action. Obtain a decision to extend, revise or abandon the work. Apply the [terminal state rules](STATUS-REGISTER.md#terminal-states) for an approved `won't-do` decision. Reassess dependencies before resuming affected work.

### Verify and close

At Step 5.6, check each criterion against the evidence. Run the [required checks](STANDING-RULES.md#verification-requirements) and record actual test results. Document validation alone cannot establish the answer.

At Step 5.7, check that the evidence supports the conclusion and that the work stayed within scope. Apply the usual review, integration and Phase 3 rules, including the [merge queue sequence](IMPLEMENTATION.md#56-verify) when applicable.

Keep the investigation open if required evidence is missing. Apply [Z3](ZAFIR-PROFILE.md#z3--completion-requirements) before releasing dependents. If the result invalidates a planning assumption, revise the affected plan before continuing.

## Lane, size and splitting

At Step 4, apply [Slice classification](CLASSIFICATION.md#slice-classification). Record the lane in the slice spec.

Trace the impact in both directions. Use the same lane criteria for both project profiles.

If the project defines a size ceiling, record it in the slice spec. Do not invent a ceiling. If the slice exceeds the project threshold, record the justification in the spec.

At Step 5.4, split the slice by domain before approval if the impact map shows either condition:

- The slice affects several domains.
- The envelope is much larger than the behaviour the slice delivers.

For a mechanical change across many files, check the [Refactor requirements](SHORT-PATHS.md#behaviour-free-refactor-r-lane). If all requirements hold, use the Refactor short path.
