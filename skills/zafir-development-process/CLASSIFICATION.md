<a id="risk-lanes"></a>

# Request and slice classification

## Purpose

Determine the applicable procedure and preparation requirements for each request and slice.

Classify the request at Step 0.

Classify each slice at Step 4.

## Request classification

Evaluate the following conditions in order.

Use the first condition that applies.

| Order | Condition | Request type |
| --- | --- | --- |
| 1 | Existing behaviour is incorrect. | Bug fix |
| 2 | The request satisfies all [refactor requirements](SHORT-PATHS.md#behaviour-free-refactor-r-lane). | Refactor (formerly R-lane) |
| 3 | The request satisfies all trivial change requirements. | Trivial change |
| 4 | None of the previous conditions applies. | Feature |

Follow the procedure that applies to the request type.

| Request type | Procedure | Initial requirement |
| --- | --- | --- |
| Bug fix | [Bug fix workflow](SHORT-PATHS.md#bug-fix-workflow) | Reproduce the failure. |
| Refactor | [Behaviour-free refactor](SHORT-PATHS.md#behaviour-free-refactor-r-lane) | Prepare the technical note and verify the initial gate. |
| Trivial change | [Trivial change](SHORT-PATHS.md#trivial-change) | Write a failing test. |
| Feature | [Planning](PLANNING.md) | Start at Step 1 or resume at the recorded step. |

## Slice classification

Classify each slice independently.

Use the project's active profile and the scope of the slice.

| Order | Condition | Lane |
| --- | --- | --- |
| 1 | The project profile is `lite`. | Lite |
| 2 | The slice satisfies at least one transversal criterion. | Transversal |
| 3 | The slice satisfies all local criteria. | Local |

A feature may contain slices with different lanes.

Record the lane in the slice spec.

## Classification criteria

### Lite

Use the Lite lane for every slice in a project with the `lite` profile.

This rule also applies to the first slice of a dependency chain.

If the project's complexity justifies a profile change, explain the reasons to the user.

Do not change the project profile without the applicable authorisation.

### Local

Use the Local lane in a `full` project when all the following conditions hold:

- The slice belongs to one module or context.
- The slice does not change a shared convention.
- The slice does not change a shared field.
- The slice does not change a shared guard.
- The slice does not introduce or change a migration.
- The slice does not start a dependency chain.

### Transversal

Use the Transversal lane in a `full` project when any of the following conditions holds:

- The slice crosses module boundaries.
- The slice crosses context boundaries.
- The slice changes a shared convention.
- The slice changes a shared field.
- The slice changes a shared guard.
- The slice introduces or changes a migration.
- The slice starts a dependency chain.

## Preparation requirements

Apply the requirements for the selected lane.

| Requirement | Lite | Local | Transversal |
| --- | --- | --- | --- |
| Acceptance scenarios | Required | Required | Required |
| Feasibility design | One line per scenario | Per scenario | Per scenario |
| Impact map | None | Short | Full |
| Delivery package, when applicable | None | Short | Full |
| Pre-mortem | None | None | Required |
| Independent implementation review | Conditional | Required | Required |

For Local and Transversal slices, require a delivery package only when the implementer did not prepare the slice.

For a Lite slice, independent implementation review is required during concurrent execution.

Follow the detailed requirements in [Preparation](PREPARATION.md#proportionality).

Do not omit a required preparation activity.

Do not impose preparation activities that the selected lane does not require.

## Classification uncertainty

If the classification is uncertain:

1. Identify the missing information.
2. Consult the applicable sources.
3. Resolve any uncertainty that you can resolve independently.
4. If uncertainty remains, explain the available classifications and their consequences.
5. Recommend a classification.
6. Ask the user for a decision.
7. Wait for the decision before you continue the affected work.

If the choice is between Local and Transversal, recommend Transversal.

Do not request confirmation when the classification criteria determine the result.

## Classification confirmation

At Step 5.1, verify that the recorded lane still matches the scope and the project profile.

If the classification is uncertain, follow [Classification uncertainty](#classification-uncertainty).
