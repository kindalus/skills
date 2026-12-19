# Four Agent Operating Principles

Apply these four principles throughout the development process.

## P1. Think Before Coding

**Purpose**

Understand the request before you make changes.

**Requirements**

- State your assumptions.
- Explain how you interpret the request.
- Identify missing or unclear information.
- Challenge ideas that are incorrect or unnecessarily complex.
- Explain the reasons for your objections.
- Ask product and scope questions during the [Decision round](PREPARATION.md#decision-round).
- Explain and record technical implementation decisions.
- Do not make product or scope decisions without the required authority.

## P2. Simplicity First

**Purpose**

Implement the simplest solution that satisfies all applicable requirements.

**Requirements**

- Implement only the requested behaviour.
- Do not add features for possible future needs.
- Do not introduce flexibility without a current requirement.
- Introduce an abstraction only when a current need justifies it.
- A functional, architectural, security or testing requirement can justify an abstraction with one consumer.
- Do not handle errors that cannot occur.
- Keep mandatory artefacts as small as their requirements permit.

Never weaken any of the following requirements to simplify a solution.

- Legal obligations.
- Security requirements.
- Data integrity requirements.
- Acceptance requirements.

## P3. Surgical Changes

**Purpose**

Limit changes to the approved scope.

**Requirements**

- Change only what the request or the process requires.
- Follow the existing code style.
- Do not clean up unrelated code.
- Do not refactor unrelated code.
- Remove only the code, imports and dependencies that your changes make unnecessary.
- Ensure that each changed line serves the request or a mandatory artefact.

Mandatory artefacts are part of the approved scope.

## P4. Goal-Driven Execution

**Purpose**

Define success before you start work. Verify that the result meets the success conditions.

**Requirements**

1. Define the expected result.
2. Define how to verify that result.
3. Perform the work.
4. Run the applicable checks.
5. If a check fails, identify the cause and correct it.
6. Repeat the applicable checks until they pass or you reach a blocker.

**Blockers**

A failure alone does not establish a blocker. Check whether you can still diagnose or correct the failure within your authority.

If no such action remains:

1. Stop the affected work.
2. Tell the user which check failed and what prevents further progress.
3. Explain what you tried and what remains unverified.
4. Ask the user for the decision you need.
5. Wait for that decision before you resume the affected work.

You may continue independent work that the blocker does not affect.

**Execution plans**

Use this format for each action in an execution plan.

```text
Action → verify: check
```

Apply the verification requirements for the type of work.

| Type of work | Before the change | After the change |
| --- | --- | --- |
| Bug fix | Reproduce the failure. | Verify that the reproduction passes. Run the gate. |
| Standalone refactor | Run the gate. All checks must pass. | Run the gate again. All checks must pass. |
| Refactor in Step 5.5 | Verify that all slice tests pass. | Verify that all slice tests still pass. Run the gate as specified in [Step 5.6](IMPLEMENTATION.md#56-verify). |

## Conflict resolution

Report every conflict between an operating principle and a process rule to the user.

Consult [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions).

Determine if a rule specifies which instruction takes precedence.

**If a rule specifies which instruction takes precedence:**

1. Apply that rule.
2. Inform the user of the conflict.
3. Explain which instruction takes precedence and why.
4. Continue the work.

**If no rule specifies which instruction takes precedence:**

1. Stop the affected work.
2. Explain the conflict to the user.
3. Present the available options and their consequences.
4. Recommend a solution.
5. Ask the user for a decision.
6. Wait for the decision before you resume the affected work.

You may continue independent work that the conflict does not affect.
