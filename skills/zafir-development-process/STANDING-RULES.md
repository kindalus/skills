# Standing rules

At Step 0, check [commit restrictions](#withheld-authorisation).
Check [dependencies](#dependency-handling) even for sequential slices.
Before each action, check which rules apply. Repeat this check when the scope or execution mode changes.

<a id="green-means-the-whole-gate"></a>

## Verification requirements

### Purpose

Verify that the changes satisfy all applicable requirements before integration.

### Verification levels

Identify the verification level when you report a result.

| Result | Meaning |
| --- | --- |
| Test passes | The selected test passes. |
| Test group passes | All tests in the selected group pass. |
| Slice tests pass | All tests for the slice pass. |
| Gate passes | All applicable checks pass. |

Use `RED`, `GREEN` and `Green step` in the context of test-driven development.

During Stage 3 of Step 5.5, run the selected tests and all previously passing tests on the same candidate before completing each green step. All must pass. One run can cover the group and the regression checks. You can run individual tests while editing.

Keep the required checks after refactoring and follow [When to run the gate](#when-to-run-the-gate).

A focused test run does not replace the gate.

### Gate contents

Run each applicable check with the commands that the repository specifies. A command can cover several checks. Count a check only if the results confirm that it ran and passed on the required inputs. Do not repeat a covered check in the same gate unless the project requires it. A slice lane never reduces the required test suite.

| Check | Requirement |
| --- | --- |
| Tests | Run the complete test suite. |
| Build | Build the project. |
| Type checking | Run the project's type checker. |
| Lint | Run the project's lint checks. |
| Database migrations | Verify each new migration on a disposable database. |
| Browser behaviour | Verify the affected behaviour in a real browser. |

For changes that run in a browser, verify that:

- The application loads.
- The affected behaviour works as specified.
- The browser console is free of errors.

### Database verification

Use a disposable database for verification.

Never use a shared database or real data.

For each reversible migration:

1. Apply the migration.
2. Reverse the migration.
3. Verify that both operations succeed.

For each irreversible migration:

1. Document the alternative procedure in the slice spec.
2. Rehearse the procedure when possible.

Acceptable alternatives include:

- Expand and contract.
- Verified backup and restore.
- Forward fix.

Do not create a reversal procedure that cannot restore the previous state.

### When to run the gate

| Condition | Required action |
| --- | --- |
| Normal slice execution | Run the gate in Step 5.6, before the review in Step 5.7. |
| Execution through a merge queue | Complete Step 5.7 first. Run Step 5.6 on the combined tree. |
| Subsequent changes to code, tests, migrations or build inputs | Run the gate again. |
| Integration | Verify that valid gate evidence covers the combined tree. |
| Feature closure | Apply [Verification at feature closure](#verification-at-feature-closure). |

Follow the additional verification requirements of the applicable short path.

### Reuse of verification evidence

Before reusing a whole gate result, verify the original passing run, its source, commands and revision. Confirm that it covered all required checks and that the relevant environment, dependencies and verification requirements remain valid. Respect project restrictions. Do not use an earlier pass to override a later failure. Resolve the failure and verify the correction.

If any condition fails or remains uncertain, run the whole gate on the required tree. Otherwise, apply the rules for the current step. A required fresh run still takes precedence.

Use the rules in [Integration queue](CONCURRENCY.md#integration-queue) to determine whether existing evidence remains valid.

| Condition | Required action |
| --- | --- |
| The combined tree is identical to the verified tree. | Reuse the existing gate evidence. |
| Only eligible documentation changes exist. | Run the applicable document validators. |
| Changes affect code, tests, migrations or build inputs. | Run the gate on the combined tree. |
| The integration produces conflicts. | Follow the conflict resolution and verification procedure in the integration queue. |

### Verification at feature closure

At [Step 6](IMPLEMENTATION.md#step-6--close-the-feature), reuse the latest integration evidence only if all conditions hold:

1. The latest integration evidence meets the [reuse conditions](#reuse-of-verification-evidence).
2. The proposed closing tree matches the verified tree or differs only in [eligible documentation](#changes-that-do-not-require-a-new-gate). Include changes from other features in the comparison. Run the applicable document validators.
3. The run covered all [applicable checks](#gate-contents) for the feature, including the contract suites for every remaining implementation. Check migration and browser evidence where applicable.
4. The project permits reuse at closure.

If any condition fails or remains uncertain, run the whole gate on the closing tree, including all required contract suites. Resolve any failures and verify the corrections before closure. An earlier pass cannot override a later failure.

### Changes that do not require a new gate

Classify each change according to its effect on the verified result.

A generated file that affects execution, testing or compilation requires the same verification as a manually edited file.

A commit that does not affect code, tests, migrations or build inputs may omit a new gate when any of the following conditions applies:

- A subsequent integration gate covers the changed tree.
- The commit only records existing gate evidence.
- The integration procedure explicitly permits the reuse of existing evidence.

Run the applicable validators for the changed files.

These validators can include:

- Register validation.
- Specification validation.
- Verification of generated files.

## Test integrity

### Purpose

Preserve the ability of tests and guards to detect incorrect behaviour and regressions.

### Protect existing tests

Never weaken a test or guard to make a check pass.

Unless an approved scenario change permits it, do not:

- Remove a test or guard.
- Skip a test or guard.
- Remove an assertion.
- Reduce the precision of an assertion.
- Change an expected result to match incorrect behaviour.
- Disable a verification mechanism.

If a test fails, identify the cause before you change the test or the implementation.

### Prefer behaviour tests

Prefer a test that verifies observable behaviour.

A **guard** is a check that detects a violation of a requirement.

A **pin** is a guard that compares an observed value with a fixed reference value.

Examples of reference values include:

- A hash.
- A regular expression.
- A text string.
- A count.

Before you introduce a new pin, document why a behaviour test cannot verify the requirement.

### Changes to existing tests

Determine which condition applies before you modify an existing test.

| Condition | Required action |
| --- | --- |
| The cause of the failure is unknown. | Investigate before you change the test or the implementation. |
| The implementation violates the approved scenario. | Correct the implementation. |
| The test contradicts the approved scenario. | Correct the test to match the approved scenario. Record why the test was incorrect. |
| The approved scenario must change. | Obtain approval through the amendment procedure in [Step 5.4](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios). |
| An approved interface change requires a mechanical update. | Apply class M1 if all its conditions hold. |
| An approved change requires a new pinned value. | Apply class M2 if all its conditions hold. |
| The applicable amendment class is uncertain. | Follow the amendment procedure in Step 5.4. |

Follow the [Mechanical amendment classes](IMPLEMENTATION.md#mechanical-amendment-classes) procedure.

### Pinned value updates

Class M2 permits an update to a pinned value only when all the following conditions hold:

- The underlying change has approval.
- The new reference value corresponds to the approved change.
- Only the pinned value changes.
- All other bytes remain unchanged.
- The guard still detects the same regression.

Obtain written confirmation of the amendment class from a reviewer who did not make the change.

Record the amendment according to the applicable procedure.

### Verification

Verify that:

- Each test still checks its approved requirement.
- Each guard still detects the violation it was designed to detect.
- No test or guard was weakened.
- Each mechanical amendment satisfies all conditions of its class.

## Register integrity

### Purpose

Keep the project register consistent with the actual state of the work.

### State changes

Before you change a state:

1. Identify the requested state transition.
2. Verify that the transition is permitted.
3. Verify that all required approvals exist.
4. Verify that all required assessments are complete for that transition.
5. Verify that the required evidence supports the new state.

If a requirement is missing:

- Reject the requested transition.
- Identify the missing requirement.
- Report what is necessary to complete the transition.

Never invent evidence or record an expected result as an actual result.

Follow the [Safe update procedure](STATUS-REGISTER.md#safe-update-procedure-for-a-skill).

### Register authority

The project has one logical register.

The register on the integration branch is authoritative.

Only the integrator may update the authoritative register.

Register copies on worker branches are provisional.

A provisional completion does not satisfy a dependency.

Verify the authoritative state before you release dependent work.

### Current state and history

- Record the current state in the applicable register row.
- Use notes to record historical context.
- Do not use a note to override the current state.
- Keep references to supporting evidence in the register.
- Commit each register update with the change it reports.

### Register validation

Validate the register according to the applicable [Register schema](REGISTER-SCHEMA.md).

A successful validator result confirms only the checks that the validator performed.

Verify the remaining requirements against their applicable sources.

These sources can include:

- Git history.
- Test results.
- Approved specifications.
- Recorded user decisions.
- Review records.

Do not report a requirement as verified without supporting evidence.

## Versioned evidence

### Purpose

Keep sufficient evidence to verify completed work.

Avoid unnecessary duplication of information in the repository.

### Evidence contents

Store evidence summaries in the repository.

Each summary must identify:

- The conclusion.
- The applicable revision.
- The source of the evidence.
- The information necessary to verify the conclusion.

Keep the following items outside the repository:

- Raw command output.
- Complete execution logs.
- Complete catalogues.
- Original consultant responses.
- Copies of input files.

Do not commit a duplicate of a file that already exists in the repository.

Reference the existing file instead.

### Reproducible evidence

Evidence is reproducible when a command can repeat the verification.

Record:

- The conclusion.
- The revision under verification.
- The command that reproduces the verification.
- The SHA-256 hash of each evidence file used to establish the conclusion.

Examples include test results, build results and automated analysis reports.

### Non-reproducible evidence

Some evidence requires access to the original source.

Record:

- The conclusion.
- The source.
- The date.
- A verifiable reference to the original record.
- The SHA-256 hash when the source is a file.

Examples include user approvals, consultant responses and recorded decisions.

Do not invent a command to reproduce evidence that requires an original record.

### External storage

Store external evidence in a persistent location.

Use the project's evidence store or a persistent directory managed by the orchestrator.

Before you reference an external file, verify that:

- The location is persistent.
- The file is available for subsequent verification.
- The reference identifies the file.
- The recorded hash matches the file.

Mark each external evidence reference as `not versioned`.

Do not reference temporary files or temporary execution directories.

### Evidence integrity

Use SHA-256 to verify file integrity.

Compute and verify hashes according to [Tool discipline](#tool-discipline).

A matching hash confirms that the file contents match the recorded version.

A matching hash alone does not prove that the conclusion is correct.

### Size guideline

Aim to keep the total size of versioned evidence summaries below 50 KB per slice.

This guideline applies only to evidence summaries.

It does not apply to:

- Source code.
- Tests.
- Specifications.
- Database migrations.
- Other required project artefacts.

If the summaries exceed 50 KB:

1. Identify redundant information.
2. Remove unnecessary duplication.
3. Preserve all required evidence.

Do not omit required evidence to meet the size guideline.

## Concurrent execution

### Purpose

Allow independent slices to execute concurrently while preserving correctness, traceability and integration safety.

### Default execution mode

Execute slices sequentially by default.

Concurrent execution requires explicit user authorisation and compliance with the [Concurrency and integration](CONCURRENCY.md) procedure.

### Authorisation

The user may authorise concurrent execution for:

- The entire project.
- A specific slice.

Record the authorisation in the applicable project document or register.

Do not request authorisation again when an existing decision covers the slice.

Set `parallelAllowed` according to [Rule Z6](ZAFIR-PROFILE.md#rules-z1z7).

Authorisation permits concurrent execution. It does not require it.

### Prerequisites

Concurrent execution requires all the following conditions:

- The gate runs reliably on the combined tree.
- An independent reviewer is available.
- The project has one designated integrator.
- The project has one authoritative integration branch.

If any prerequisite is missing, execute slices sequentially.

Every slice that executes concurrently requires an independent implementation review. This requirement also applies to Lite slices.

### Admission

The integrator decides when each slice can start.

Before admitting a slice for concurrent execution, verify that:

- The user has authorised concurrent execution for the slice.
- The slice has approval from Step 5.4.
- The authoritative register identifies the slice as implementable.
- All dependencies are complete in the authoritative register.
- The freshness check passes.
- Sufficient execution capacity is available.
- No applicable rule requires sequential execution.

The integrator processes admission decisions one at a time.

Follow the [Admission](CONCURRENCY.md#admission) procedure.

### Execution capacity

The default execution capacity is three units.

| Slice type | Required capacity |
| --- | ---: |
| Lite | 1 unit |
| Local | 1 unit |
| Transversal | 2 units |

The project may define a different capacity.

Do not exceed the configured capacity.

Reduce concurrent execution when the available resources cannot support the configured capacity.

Two transversal slices may execute concurrently only when:

- Sufficient capacity is available.
- The slices belong to separate domains.
- The slices share no function.
- All other admission requirements are satisfied.

### Dependency handling

Execute dependent slices sequentially.

A dependency can involve behaviour, a contract, a decision or information that another slice provides.

Check direct and indirect dependencies.

Overlapping file paths alone do not establish a dependency.

Different file paths do not establish independence.

Apply any stricter concurrency restrictions that the project has adopted.

If you discover a dependency during execution:

1. Pause the later slice.
2. Reassess its admission.
3. Continue independent work.
4. Resume the affected slice when all admission requirements are satisfied.

### Integration

The integrator performs one integration at a time.

An integration may contain one slice or a batch of eligible changes.

Follow the [Integration queue](CONCURRENCY.md#integration-queue) procedure.

Verify that valid gate evidence covers the combined tree before integration.

## Branch management

### Purpose

Isolate changes, preserve commit history and prevent unverified changes from entering the integration branch.

### Branch ownership

Use a separate branch for each:

- Slice.
- Bug fix.
- Trivial change.
- Refactor.

This requirement applies to sequential and concurrent execution.

Only the integrator may update the integration branch.

### Branch creation

Create each slice branch at its `base`.

For new work, use the Phase 1 commit as the base. Preserve the base of [earlier combined commits](MIGRATION.md#earlier-combined-commits).

Create Phase 2 commits on the slice branch.

Follow the applicable [Short paths](SHORT-PATHS.md) procedure for other types of work.

### Branch updates

Use `git merge` to update branches.

When a slice requires an update, merge the integration branch into the slice branch.

Follow the [Integration queue](CONCURRENCY.md#integration-queue) procedure.

### Preservation of commit history

Preserve the original commits and their identifiers.

The register uses commit identifiers as evidence of completed work.

Do not use the following operations to update or integrate branches:

- `git rebase`
- `git merge --squash`
- `git cherry-pick`

### Commits with failing tests

Create commits that intentionally contain failing tests only on the applicable work branch.

These commits include:

- The RED test suite for a slice.
- A failing reproduction of a bug.
- A failing test for a trivial change.

Preserve these commits in the Git history after integration.

Verify the combined tree before you publish it on the integration branch.

### Integration methods

Use the integration method that applies to the operation.

| Operation | Method |
| --- | --- |
| Update a work branch | `git merge` |
| Integrate an individual change | `git merge --no-ff` except for the [single-commit refactor exception](CONCURRENCY.md#sequential-shortcut) |
| Add an individual change to a batch branch | `git merge --no-ff` |
| Publish a verified batch | Fast-forward or `git merge --no-ff` |

Verify that the integration branch has not changed since the applicable verification.

If it has changed, follow the update and verification procedure in [Concurrency and integration](CONCURRENCY.md).

### Integration and completion

Integration and completion are separate events.

A slice is complete only when all the following conditions hold:

- The implementation is integrated.
- All applicable checks have passed.
- The required reviews are recorded.
- All required phase commits exist.
- The authoritative register contains the required evidence.

When Phase 3 follows integration, complete Phase 3 before you mark the slice as `done` in the authoritative register.

Release dependent work only after the authoritative register confirms completion.

Apply [Rule Z3](ZAFIR-PROFILE.md#rules-z1z7).

## Independent review

### Purpose

Verify the work without influence from its author when independent review is required.

### Requirements

Apply the [review requirements](ROLES.md#review-requirements).

Verify reviewer eligibility before the review starts.

Record the review evidence according to [Review evidence](ROLES.md#review-evidence).

## Commits are the markers

### Purpose

Preserve the history and evidence of each process phase.

### Commit authorisation

When the user invokes this development process, the user authorises the commits explicitly required by the applicable procedures.

Reading, discussing or reviewing this skill does not authorise commits. Commit authorisation applies when the user requests execution of the development process.

This authorisation satisfies a standing instruction to commit only on user request.

Ask the user for authorisation before you create any other commit.

### Commit timing

Create each required commit at the point specified by the applicable procedure.

Do not postpone required commits to combine unrelated phases.

Apply only the commit combinations that the applicable procedure explicitly permits.

### Commit contents

Before each commit:

1. Run `git status`.
2. Identify the changes that belong to the current phase.
3. Stage only those changes.
4. Verify the staged changes.

Preserve unrelated user changes.

### Commit identification

Each slice commit must include the applicable trailers.

```text
Slice: <id>
Phase: <phase>
```

| Phase | Value |
| --- | --- |
| Preparation | `1` |
| Implementation | `2` |
| Completion | `3` |
| Integration | `integration` |

Follow [Rule Z7](ZAFIR-PROFILE.md#rules-z1z7) and the applicable compatibility profile.

### Withheld authorisation

If the user prohibits a required commit:

1. Respect the instruction.
2. At Step 0, explain which evidence the process cannot obtain for `base`, phase commit identifiers and Rule Z3.
3. Record the exception according to [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions).
4. Do not report the affected phase as complete without the required evidence.

## Tool discipline

### Purpose

Read only the information necessary to perform the current task.

Use tools to retrieve, modify and verify information.

### JSON files

Use `jq` or Python to read and write JSON files.

- Select records by identifier.
- Merge records by identifier.
- Use scripts to perform merges.
- Inspect only the changed lines.
- Do not load an entire JSON file to answer a question about one record.

The skill provides the following tools.

| Tool | Purpose |
| --- | --- |
| `scripts/json_get.py` | Retrieve a value or record. |
| `scripts/json_merge_by_id.py` | Merge records by identifier. |

The merge script performs a dry run unless you specify `--write`.

### Hashes

Use the following tools to calculate SHA-256 hashes:

- `sha256sum`
- Python `hashlib`

Use `sha256sum -c` or a verification script to compare hashes.

A verification script must report the number of checks and any mismatches.

Do not verify a hash by visual inspection.

### Markdown and source code

Use `graft` or `rg` to locate the required information.

| Command | Purpose |
| --- | --- |
| `graft ask "<question>" --source` | Find relevant information and its sources. |
| `graft skeleton <file>` | Inspect the file structure. |
| `graft grep "<literal>"` | Find a literal expression. |
| `rg -n "<pattern>"` | Locate matching lines. |

When you use `rg`, read the relevant line ranges.

Read an entire document only when the applicable procedure requires it.

### Command output

Limit command output to approximately 40 lines when the result can exceed that size.

Use `head`, `tail` or a script to summarise the output.

For validation results, report:

- The summary.
- The number of failures.
- The failed cases.

## Talking to the user

### Purpose

Give the user the information necessary to understand the result or make a decision.

### Communication requirements

Apply the principles of ASD-STE100 to user communication when the selected language permits it.

- Use clear and concise language.
- Present the result or required decision first.
- Use short sentences.
- Express one idea per sentence.
- Use consistent terminology.
- Include only the information necessary for the user to act.
- Use tables to present comparable information.
- Use ASCII diagrams when they clarify a relationship, sequence or decision.
- Respect the user's language preferences.

When you request a decision:

1. Explain the issue.
2. Present the available options.
3. Explain the consequences of each option.
4. Recommend an option.
5. Explain the recommendation.

### Writing quality

Before you send a message, read `~/.agents/skills/unslop/SKILL.md`.

Apply its writing rules to the message.
