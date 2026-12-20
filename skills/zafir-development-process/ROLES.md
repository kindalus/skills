# Roles

## Role definitions

Each role has specific responsibilities and decision authority.

| Role | Responsibility |
| --- | --- |
| **User** | Owns the project. Defines the required product behaviour and scope. |
| **Slice Lead** | Is accountable to the user for the preparation and execution of a slice. |
| **Integrator** | Manages admission and integration. Only the integrator can write to the integration branch and the authoritative register. |
| **Implementer** | Writes the tests and code for a slice. An implementer can be a person, a team or an agent. |
| **Reviewer** | Examines the work against the applicable requirements. Reports findings and records the review results. |

The term **worker** refers to the implementer.

## Decision authority

Use the following table to determine who makes each decision.

| Decision | Authority |
| --- | --- |
| Product behaviour | User |
| Project scope | User |
| Compliance decisions | User |
| Required user approvals | User |
| Exceptions to process rules | User |
| Decisions that are difficult to reverse | User |
| Technical strategy for a slice | Slice Lead |
| Technical issues that the implementer cannot resolve within the approved scope | Slice Lead |
| Changes in a new area | Slice Lead |
| Implementation details within the approved slice spec | Implementer |
| Pre-authorised amendments, unless reserved for the integrator | Implementer |
| Admission order | Integrator |
| Integration order and batches | Integrator |
| Technical integration conflicts within the approved scope | Integrator |
| Migration renumbering under class M3 | Integrator |
| Review findings | Reviewer |
| Confirmation of amendment classes | Reviewer |

All decisions remain subject to [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions).

### Integration conflicts

The integrator resolves technical integration conflicts within the approved scope.

Stop the integration if the proposed resolution affects any of the following:

- Approved behaviour.
- A rule that belongs to another slice.
- A compliance proof.
- A guard that belongs to another slice.

Refer technical decisions within the approved scope to the Slice Lead.

Refer product, scope and compliance decisions to the user.

Resume integration after the applicable decision.

## Multiple roles

A person or agent may perform more than one role.

For example, the Slice Lead may also act as the integrator or implementer.

A person or agent who performs multiple roles must satisfy the requirements of each role.

The separation requirements for independent reviews always apply.

## Review independence

### Self-review

A self-review occurs when the author reviews their own work.

Use the [review requirements](#review-requirements) to determine when self-review is permitted.

Self-review does not remove other applicable review requirements.

### Independent review

An independent reviewer must not have produced or directed the work under review.

The independent reviewer may be:

- The user.
- Another person.
- A separate agent session.

Apply the independence requirement to the specific work under review.

| Review | Required independence |
| --- | --- |
| Pre-mortem | The reviewer did not prepare or direct the preparation of the slice spec. |
| Implementation review | The reviewer did not write or direct the implementation changes. |
| Integration review | The reviewer did not perform or direct the integration changes under review. |

### Review requirements

Apply the lane rules to implementation slices and investigations. Concurrent execution always requires independent review, even when the author may review the same work in sequential execution.

| Work | Review requirement |
| --- | --- |
| Local slice | Independent review |
| Transversal slice | Independent review |
| Sequential standalone refactor that still meets all [simplified procedure conditions](SHORT-PATHS.md#simplified-standalone-refactor) | Self-review permitted |
| All other standalone refactors | Independent review |
| Concurrent execution, including Lite slices | Independent implementation review |
| Sequential Lite slice | Self-review permitted |
| Sequential [trivial change](SHORT-PATHS.md#trivial-change) that still meets all eligibility conditions | Self-review permitted |
| Sequential bug fix with [Lite impact and risk](CLASSIFICATION.md#classification-criteria) confirmed | Self-review permitted |
| All other bug fixes, including those with insufficient evidence | Independent review |
| Pre-mortem required by the preparation procedure | Independent review |
| Integration changes that require review | Independent review |
| Amendment class confirmation | Written confirmation by a reviewer who did not write the changes |

### Agent eligibility

An independent agent reviewer must start with only the applicable work, its specification and this process.

- A new agent session that satisfies these conditions qualifies.
- The author's agent session does not qualify.
- An agent that received the author's conclusions does not qualify.
- For transversal slices, prefer a different model family when one is available.

## Review evidence

Record the review in `evidence.reviews` when the register requires it.

Include:

- The identity of the reviewer.
- The review date.
- The model name, if the reviewer is an agent.

For Step 5.7, identify the reviewed version and outcome. For a limited follow-up, reference the complete review and identify the corrections, affected areas and how each finding was resolved. Reuse existing evidence references. Preserve earlier records.

Record amendment class confirmations in writing according to the applicable amendment procedure.
