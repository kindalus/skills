# Precedence and exceptions

## Purpose

Determine which instruction applies when two instructions conflict.

Explain to the user which instruction takes precedence and why.

## Mandatory restrictions

### Hard constraints

Do not violate any of the following requirements:

- Applicable legal obligations.
- Security requirements for deployable builds.
- Integrity of real data.
- Privacy of real data.

The user cannot authorise an exception to these requirements.

### Operating environment

Respect the restrictions that the operating environment imposes.

If an instruction violates a mandatory restriction:

1. Identify the restriction.
2. Explain why you cannot perform the requested action.
3. Offer the closest alternative that satisfies the restriction.

## Technical limitations

A technical limitation can prevent an action without prohibiting the intended result.

If a technical limitation prevents an action:

1. Identify the cause.
2. Look for an alternative that satisfies the applicable requirements.
3. Use the alternative if it falls within your authority.
4. If no valid autonomous action remains, follow the blocker procedure in [P4. Goal-Driven Execution](PRINCIPLES.md#p4-goal-driven-execution).

## Precedence rules

The numbers identify the rules. They do not establish a general order of priority.

Apply the rule that matches the conflict.

| Rule | Conflicting instructions | Instruction that takes precedence |
| --- | --- | --- |
| 1 | Explicit user instruction and process rule | Explicit user instruction |
| 2 | Governing context and Simplicity First | Governing context |
| 2 | Governing context and slice order | Governing context |
| 3 | Short path and a step that the short path explicitly replaces | Short path |
| 4 | Specific step and general process rule | Specific step |
| 5 | Repository instruction and process default | Repository instruction |
| 5 | Repository instruction and mandatory process step | Ask the user for a decision. |

### Rule 1. Explicit user instructions

The user may change or waive a process requirement.

Record the exception according to [Exception records](#exception-records).

Mandatory restrictions always apply.

### Rule 2. Governing context

Follow the governing context when simplicity or the recommended slice order conflicts with an applicable requirement.

The user may change previous project decisions.

Mandatory restrictions always apply.

### Rule 3. Short paths

A short path replaces only the steps that it explicitly identifies.

All other applicable requirements remain in force.

### Rule 4. Specific steps

When a specific step conflicts with a general process rule, follow the specific step.

Report any remaining conflict as a process defect.

### Rule 5. Repository instructions

Follow the applicable repository instructions for:

- Commands.
- File and directory structure.
- Commit format.
- Tools.

Repository instructions include `AGENTS.md`, `CLAUDE.md` and continuous integration requirements.

Preserve all mandatory evidence.

If a repository instruction prevents compliance with a mandatory process step, ask the user for a decision.

**Example**

A repository requires a specific commit format.

If that format permits the mandatory `Slice:` and `Phase:` trailers, use it.

If that format prohibits the required trailers:

1. Stop the affected commit.
2. Explain which evidence the process requires.
3. Explain which repository instruction prevents you from recording that evidence.
4. Ask the user for a decision.
5. Wait for the decision before you make the affected commit.

### Rule 6. Document structure

Use the following rules to determine which process governs each document structure.

| Document | Governing process |
| --- | --- |
| Wiki pages | `llm-wiki` |
| Project specifications | `zafir-development-process` |

## Previous project decisions

Check whether the new instruction conflicts with a previous project decision.

**If the user explicitly changes a previous decision:**

1. Apply the new decision.
2. Record the change in the applicable authoritative document.
3. Preserve all required approvals that the user has not explicitly waived.

**If the new instruction appears to conflict with a previous decision:**

1. Identify the previous decision.
2. Explain the conflict and its consequences.
3. Ask the user whether the previous decision must change.
4. Wait for the answer before you continue the affected work.

## Exception records

Record each authorised exception in the applicable location.

| Exception | Record |
| --- | --- |
| Project decision | Decisions entry in the applicable document |
| Execution state or process exception affecting a register row | Register note |
| Slice-specific requirement | Slice spec |

Follow the applicable register update procedure when an exception affects a register row.

## Unresolved conflicts

If no rule determines which instruction takes precedence, follow [Conflict resolution](PRINCIPLES.md#conflict-resolution).
