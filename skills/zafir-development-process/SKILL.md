---
name: zafir-development-process
description: Use the Zafir development process to plan, implement, verify and integrate software changes. Apply the Four Agent Operating Principles, test-first development, incremental delivery, independent review and controlled integration. Use short paths for bug fixes, refactors and trivial changes.
disable-model-invocation: true
license: MIT
---

# Zafir Development Process

## Purpose

This skill defines the Zafir software development process.

Use it to plan, implement, verify and integrate software changes.

Apply the [Four Agent Operating Principles](PRINCIPLES.md#four-agent-operating-principles) throughout the process.

Start each request at [Step 0](#step-0--apply-this-skill).

## Essential rules

- Check the [governing context](GOVERNING-CONTEXT.md) before each decision.
- Work within the approved scope. Preserve existing user work.
- Resume at the verified resume point. Do not repeat approved work.
- Write tests before you implement new or changed behaviour.
- Never weaken a test or guard to make a check pass.
- Preserve Git history and the original commit identifiers.
- Follow the applicable [review requirements](STANDING-RULES.md#independent-review).
- Verify results before you report completion. Never invent evidence.
- Release dependent work only when the authoritative register confirms completion.

## Development workflow

For a new feature, follow this sequence.

```text
Step 1   Check governing context
            |
Step 2   Brainstorm
            |
Step 3   Define architecture and design
            |
Step 4   Plan the slices
            |
            v
         +-------------------------+
Step 5   | Prepare the slice       |
         | Implement the slice     |
         | Verify and review       |
         | Integrate the changes   |
         +-------------------------+
            |
         Repeat for each slice
            |
Step 6   Close the feature
```

Do not start a new feature at Step 4.

Use the applicable short path for:

- Bug fixes.
- Refactors.
- Trivial changes.

Determine the preparation requirements according to [Request and slice classification](CLASSIFICATION.md#request-and-slice-classification).

Follow [Procedures and references](#procedures-and-references) for the detailed procedures.

This skill does not install software or modify `AGENTS.md`.

## Process version

**Process version:** 2026-12-19.2

If a slice started Step 5.5 under an earlier version, complete that slice under the same version.

Record the applicable version in a dated note in the slice spec.

Consult [MIGRATION.md](MIGRATION.md) for process revisions and the actions required to adopt them.

## Document loading rules

At Step 0, read the introduction to [Short paths](SHORT-PATHS.md#short-paths). Follow [Request classification](CLASSIFICATION.md#request-classification) in order.
Read only the eligibility conditions until you select a procedure. Stop at the first match.

- For new work, read the applicable sections of the selected procedure before presenting the execution plan. Start new features at [Step 1](PLANNING.md#step-1--governing-context-check).
- For work in progress, [verify the resume point](#04-determine-the-resume-point). Read the procedure for the first incomplete action.
- For a feature, read [Lite project](SHORT-PATHS.md#lite-project) as soon as the provisional or confirmed profile is `lite`.

For each step, use the [procedure index](#procedure-index) to find the required documents.
Also check the [core references](#core-references) and [references that apply across steps](#references-that-apply-across-steps).
Read the applicable sections before you act. Read a whole document when the procedure requires it.

## Step transition

Before you start a step:

1. Read the applicable procedure.
2. Check its entry conditions.
3. Identify the required approvals. Confirm that you have those required to start.

Before you leave a step:

1. Check the exit conditions and the evidence for each required result.
2. Confirm that you obtained the approvals required to complete the step.
3. Check that you updated the register and made each required commit at the specified time.
4. Identify the next permitted action.

Follow the [commit markers](STANDING-RULES.md#commits-are-the-markers) during the step. Do not defer commits until the exit check.
If a required condition is missing, stop the affected work. Follow the applicable procedure to resolve the issue.

<a id="read-the-applicable-procedure"></a>

## Procedures and references

### Purpose

Identify the procedure, required documents and expected results for each step.

### Instructions

1. Start at [Step 0](#step-0--apply-this-skill).
2. Identify the applicable procedure.
3. Read the required references before you perform the step.
4. Resume previously started work at the verified resume point.
5. Do not repeat approved work.

The references in this section are mandatory when their conditions apply.

### Core references

Read the applicable rules before you act. The standing rules apply throughout the process, including short paths.

| Subject | Required reference |
| --- | --- |
| <a id="terms"></a>Process vocabulary | [TERMS.md](TERMS.md) |
| <a id="four-agent-operating-principles"></a>Agent decisions and actions | [PRINCIPLES.md](PRINCIPLES.md) |
| <a id="roles"></a>Responsibilities and decision authority | [ROLES.md](ROLES.md) |
| <a id="governing-context"></a>Requirements and constraints | [GOVERNING-CONTEXT.md](GOVERNING-CONTEXT.md) |
| <a id="standing-rules"></a>Rules for all work | [STANDING-RULES.md](STANDING-RULES.md) |
| <a id="risk-lanes"></a><a id="request-and-slice-classification"></a>Request types and slice lanes | [CLASSIFICATION.md](CLASSIFICATION.md) |
| <a id="precedence-and-exceptions"></a>Conflicting instructions and exceptions | [PRECEDENCE.md](PRECEDENCE.md) |

<a id="green-means-the-whole-gate"></a>See [Verification requirements](STANDING-RULES.md#verification-requirements) for the checks that apply to each change.

### Procedure index

For `kind = investigation`, use the [investigation procedure](SLICE-DISCIPLINE.md#investigations) for the expected results of Steps 4 and 5.

| Step | Expected result | Required references |
| --- | --- | --- |
| 0. Apply this skill | Request type, resume point, working tree status and execution plan | [SKILL.md](#step-0--apply-this-skill), [Short paths introduction](SHORT-PATHS.md#short-paths) |
| 1. Check governing context | Applicable sources and missing information | [PLANNING.md](PLANNING.md#step-1--governing-context-check), [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| 2. Brainstorm | Approved `brainstorm.md` and provisional project profile, when applicable | [PLANNING.md](PLANNING.md#step-2--brainstorm), [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| 3.1. Define architecture | Approved architecture and confirmed project profile | [PLANNING.md](PLANNING.md#31-project-architecture-docsspecsarchitecturemd), [ARCHITECTURE-GUIDELINE.md](ARCHITECTURE-GUIDELINE.md), [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| 3.2. Design the feature | Approved `design.md` or recorded deferral | [PLANNING.md](PLANNING.md#32-feature-design-docsspecsfeature-slugdesignmd), [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| 4. Plan the slices | Slice specs, classifications, dependencies, register rows and execution order | [PLANNING.md](PLANNING.md#step-4--plan-cut-into-slices), [SLICE-DISCIPLINE.md](SLICE-DISCIPLINE.md), [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| 5.1. Identify the slice | Selected slice and confirmed classification | [PREPARATION.md](PREPARATION.md#51-pick-or-create-the-slice) |
| 5.2. Refine the slice | Resolved requirements or recorded blockers | [PREPARATION.md](PREPARATION.md#52-refine-and-stress-test-the-slice) |
| 5.3. Maintain documentation | Current specifications and register | [PREPARATION.md](PREPARATION.md#53-keep-documentation-in-sync), [STATUS-REGISTER.md](STATUS-REGISTER.md) |
| 5.4. Define acceptance scenarios | Approved slice spec and required preparation artefacts | [PREPARATION.md](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios), [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| 5.5. Implement the slice | Implementation plan, tests, implementation and refactoring | [IMPLEMENTATION.md](IMPLEMENTATION.md#55-plan-write-the-slices-tests-then-implement-one-test-at-a-time), [SLICE-DISCIPLINE.md](SLICE-DISCIPLINE.md) |
| 5.6. Verify | Gate results and verification evidence | [IMPLEMENTATION.md](IMPLEMENTATION.md#56-verify) |
| 5.7. Review | Review results, corrections and review evidence | [IMPLEMENTATION.md](IMPLEMENTATION.md#57-review-before-done) |
| Integration | Integrated changes and combined-tree evidence | [CONCURRENCY.md](CONCURRENCY.md#integration-queue) |
| 6. Close the feature | Closed feature, updated documentation and metrics | [IMPLEMENTATION.md](IMPLEMENTATION.md#step-6--close-the-feature) |

### Commit index

| Step | Commit marker |
| --- | --- |
| 0 | None |
| 1 | None |
| 2 | On approval |
| 3.1 | On approval if Step 3.1 has changes. See [default deferral](PLANNING.md#default-deferral-in-the-architecture-commit). |
| 3.2 | On approval or deferral unless Step 3.1 already recorded the same deferral and no changes remain |
| 4 | On plan agreement or after verifying the [single-slice rule](PLANNING.md#single-slice-rule) |
| 5.1 | None |
| 5.2 | Include the results in Phase 1 |
| 5.3 | Commit each update with the change that requires it |
| 5.4 | Phase 1 |
| 5.5 | Phase 2 |
| 5.6 | Record the verification evidence in the applicable phase |
| 5.7 | Phase 3 |
| Integration | Integration commit or the verified refactor commit under the [sequential shortcut](CONCURRENCY.md#sequential-shortcut) |
| 6 | Feature closure commit |

Follow the applicable procedure for the exact commit contents and permitted phase combinations.

### Special execution rules

- [Step 5.3](PREPARATION.md#53-keep-documentation-in-sync) applies throughout Step 5.
- Apply the [preparation requirements](PREPARATION.md#proportionality) of the selected lane.
- Apply the [short path](SHORT-PATHS.md) when the request qualifies for one.
- Apply the [approved project profile](SPEC-LAYOUT.md#profile-and-architecture-style).
- Follow the [merge queue procedure](CONCURRENCY.md#integration-queue) when it changes the order of verification, review and integration.
- Follow the applicable [independent review requirements](ROLES.md#review-requirements).

### References that apply across steps

| Condition | Required reference |
| --- | --- |
| Read or update the register | [STATUS-REGISTER.md](STATUS-REGISTER.md) |
| Create, validate or extend the register | [REGISTER-SCHEMA.md](REGISTER-SCHEMA.md) |
| Migrate a register | [MIGRATION.md](MIGRATION.md) |
| Resolve a reference to a section that no longer exists | [MIGRATION.md](MIGRATION.md#moved-sections) |
| Read or write specifications | [SPEC-LAYOUT.md](SPEC-LAYOUT.md) |
| Execute slices concurrently | [CONCURRENCY.md](CONCURRENCY.md) |
| Integrate changes | [CONCURRENCY.md](CONCURRENCY.md#integration-queue) |
| Apply a short path | [SHORT-PATHS.md](SHORT-PATHS.md) |

## Step 0 — Apply this skill

### Purpose

Identify the requested work, determine the next action and prepare the execution plan.

### Entry

Perform this step for each request that uses this development process.

### References

Read this file. Follow the [document loading rules](#document-loading-rules).

### Procedure

#### 0.1 Check repository instructions

Read the applicable repository instructions.

Identify the repository requirements for commands, tools, file locations and commit formats.

Apply [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions).

#### 0.2 Classify the request

Determine the request type according to [Request classification](CLASSIFICATION.md#request-classification).

If the classification is uncertain, follow [Classification uncertainty](CLASSIFICATION.md#classification-uncertainty).

For a new project, use the `full` profile until Step 2 establishes a provisional profile.

#### 0.3 Identify the requested work

Identify the project, feature or slice that the user wants to create, change or resume.

Use the following sources when applicable:

- The user request.
- The current conversation.
- The authoritative register.
- Existing specifications.
- The execution system.

If the requested work is unambiguous, continue without asking for confirmation.

If several interpretations remain possible:

1. Identify the available options.
2. Ask the user which work to perform.
3. Wait for the answer before you continue the affected work.

#### 0.4 Determine the resume point

Check whether the project has a register.

**If the register exists:**

1. Follow [Reading the register](STATUS-REGISTER.md#reading-the-register).
2. Identify the current state of the requested work.
3. Identify the next required action.
4. Verify whether another implementer is already performing that action.

Do not duplicate work in progress.

**If the register does not exist:**

| Condition | Required action |
| --- | --- |
| New project | Start at Step 1. |
| New feature | Start at Step 1. |
| Short path | Follow the applicable short path. |
| Existing work with sufficient evidence | Resume at the first incomplete action. |
| Existing work with insufficient evidence | Ask the user to resolve the uncertainty. |

Use existing specifications, recorded approvals, Git history and verification evidence to establish the resume point.

Do not invent previous decisions, approvals or completion states.

If the next step requires a register, establish the required register before you perform that step.

Do not repeat approved work.

#### 0.5 Check the working tree

Run `git status`.

Identify existing changes and determine whether they affect the requested work.

| Condition | Required action |
| --- | --- |
| The working tree is clean. | Continue. |
| Existing changes are unrelated. | Preserve them and continue. |
| Existing changes are related but separable. | Preserve them and continue if you can isolate the requested changes. |
| Existing changes conflict with the requested work. | Stop the affected work and ask the user for a decision. |
| Uncertain ownership prevents safe separation. | Stop the affected work and ask the user for a decision. |

Do not discard, revert or commit unrelated changes without user authorisation.

#### 0.6 Present the execution plan

State the request type, the intended result and the planned marker commits. For each action, give the check that confirms success. Keep the plan brief for a single change.

Include these details when they apply:

- For resumed work, identify the first incomplete action.
- If existing changes affect the work, explain how you will protect them.
- If a blocker remains, identify the affected action and the decision or evidence needed.

Include any additional details required by the selected procedure or requested by the user.

Follow [Goal-Driven Execution](PRINCIPLES.md#p4-goal-driven-execution) when you prepare the plan.

If the user prohibits required commits, follow [Withheld authorisation](STANDING-RULES.md#withheld-authorisation).

The execution plan does not require user approval unless the user explicitly requests it.

Presenting the execution plan does not replace any subsequent approval.

Read the applicable procedure before you perform the next action.

### Exit

Step 0 is complete when:

- The request type is established.
- The requested work is identified.
- The starting point or resume point is established.
- The working tree status is known.
- The execution plan is presented.

Do not start an action that depends on an unresolved decision.

### Commit

Do not create a commit during Step 0.
