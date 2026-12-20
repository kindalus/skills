<a id="risk-lanes"></a>

# Request and slice classification

## Purpose

Determine the applicable procedure and preparation requirements for each request and slice.

At Step 0, classify the request. [Trace the impact](#trace-the-impact) before using a short path.

Classify each slice at Step 4.

## Request classification

Evaluate the following conditions in order.

Use the first condition that applies.

| Order | Condition | Request type |
| --- | --- | --- |
| 1 | Existing behaviour is incorrect. | Bug fix |
| 2 | The request satisfies all [refactor requirements](SHORT-PATHS.md#behaviour-free-refactor-r-lane). | Refactor (formerly R-lane) |
| 3 | The request satisfies all [trivial change requirements](SHORT-PATHS.md#trivial-change). | Trivial change |
| 4 | None of the previous conditions applies. | Feature |

Follow the procedure that applies to the request type.

| Request type | Procedure | Initial requirement |
| --- | --- | --- |
| Bug fix | [Bug fix workflow](SHORT-PATHS.md#bug-fix-workflow) | Reproduce the failure. |
| Refactor | [Behaviour-free refactor](SHORT-PATHS.md#behaviour-free-refactor-r-lane) | Check [eligibility for the simplified procedure](SHORT-PATHS.md#simplified-standalone-refactor). Confirm the scope and run the initial gate. |
| Trivial change | [Trivial change](SHORT-PATHS.md#trivial-change) | Write a failing test. |
| Feature | [Planning](PLANNING.md) | Start at Step 1 or resume at the recorded step. |

## Slice classification

Classify each implementation slice and investigation by its actual impact and functional risk. Use the same criteria in `lite` and `full` projects. Keep the project profile unchanged.

### Trace the impact

1. Identify what changes. Compare the current and proposed inputs, outputs, errors, state changes and side effects.
2. Trace consumers. Check callers, readers of stored data, event subscribers and users of the result.
3. Trace dependencies. Check what the code calls, reads, writes or publishes. Check which values you send, when you send them and in what order. Check how the code uses each response.
4. Assess the consequences of an incorrect result. Consider who could be affected, the severity of the harm and whether the change can be reversed.

Follow each affected path through indirect consumers and dependencies. Stop at a boundary when evidence shows that the relevant behaviour and effects stay the same. A reference alone does not prove impact. Check contracts, tests and actual use. An unchanged signature can still carry a different value.

For an investigation, assess the reach and risk of the answer that other work will rely on.

For a short path, use the same four checks to confirm eligibility. Resolve any uncertainty about scope or eligibility before continuing.

For a [trivial change](SHORT-PATHS.md#trivial-change), confirm eligibility before selecting a reviewer. If the change no longer qualifies, follow the reclassification procedure in that section.

For a sequential bug fix, check [Transversal](#transversal) first. If any criterion applies, require independent review. Otherwise, check whether the evidence confirms all [Lite criteria](#lite). Apply the [review requirements](ROLES.md#review-requirements). If evidence is insufficient, require independent review.

You do not need to distinguish Local from Transversal solely to select a reviewer. This check requires no additional slice spec, impact map or commit.

## Classification criteria

Use the first matching lane. Record the lane and a brief reason in the slice spec. Cite the evidence for the affected boundaries and the functional risk. Reuse the impact map when available. If evidence is missing, follow [Classification uncertainty](#classification-uncertainty).

### Transversal

Use Transversal if any condition holds:

- The effect reaches another module or context.
- The change affects a shared contract, field, convention or guard.
- The slice introduces or changes a migration, or starts a dependency chain.
- A credible failure could cause serious harm, even within one function. Examples include incorrect tax charges, unauthorised access and irreversible data loss.

### Lite

Use Lite only when all conditions hold:

- The effect is isolated to one behaviour and can be verified directly.
- No other consumer or dependency needs to adapt. The change preserves shared contracts and side effects outside that behaviour.
- The consequences of an error are minor and easy to reverse.

### Local

Use Local for the remaining changes confined to one module and context. Examples include a change to several internal rules or a reversible error that requires manual correction.

### Examples

| Change | Evidence | Lane |
|---|---|---|
| Adjust spacing on one screen | No other view changes. A visual check covers the change. Errors are easy to reverse. | Lite |
| Change the type of a private aggregate property | Several internal rules need changes. Stored data and external contracts stay the same. Errors require local correction. | Local |
| Change a pure function | The result determines the tax charged on invoices. An incorrect result can cause financial harm. | Transversal |
| Change the order of steps in a saga | The change affects payment retries and stock compensation in other modules. | Transversal |

## Preparation requirements

For the selected lane, follow the [preparation table](PREPARATION.md#proportionality). Check the [review requirements](ROLES.md#review-requirements) for the lane and execution mode.

## Classification uncertainty

If the classification is uncertain:

1. Identify the missing information.
2. Consult the applicable sources.
3. Resolve any uncertainty that you can resolve independently.
4. If uncertainty remains, explain the available classifications and their consequences.
5. Recommend a classification.
6. Ask the user for a decision.
7. Wait for the decision before you continue the affected work.

If several lanes remain possible, recommend the one with the most preparation requirements.

Do not request confirmation when the classification criteria determine the result.

## Classification confirmation

At Step 5.1, check whether the evidence from Step 4 still covers the current scope, consumers, dependencies and consequences of failure. If it does and the criteria still support the recorded lane, reuse the assessment.

If evidence is missing or no longer applies, [trace the impact](#trace-the-impact) again. Limit the check to affected paths only when you can establish their boundaries. Reassess the lane whenever new evidence changes the impact or risk. Update the spec as needed and complete any missing preparation before proceeding. Recheck admission, capacity and review requirements. Apply the [reapproval rules](SPEC-LAYOUT.md#changes-and-reapproval) when applicable.

If the classification is uncertain, follow [Classification uncertainty](#classification-uncertainty).
