# Preparation with subagents

Use Zafir `PREPARATION.md` for Steps 5.1–5.4. The Slice Lead prepares one slice in the [preparation worktree](SKILL.md#worktrees). When a preparer already delivered a valid approval, verify it and resume instead of preparing again.

1. **5.1.** Locate the registered slice and approved scope. Check ownership, `specifiable.value`, dependencies and preparation timing. If a dependency is executing, wait for its Phase 3 or integration. Only a recorded [parallel exception](SKILL.md#provisional-work) can change this timing. Confirm the lane from actual effects on consumers and dependencies.
2. **5.2.** Check governing sources and contracts. Resolve technical details within scope. Use a consultant for a specific gap or required independent check. Group unanswered owner decisions with options and a recommendation. Stop affected work on a missing required source or unresolved prerequisite.
3. **5.3.** Keep the specification, register proposal, applicable wiki and compliance records consistent throughout preparation. Reference decisions already recorded.
4. **5.4.** Reuse approved seams. Define scenarios, feasibility, test order, fixtures, commands and guards. For investigations use criteria and verification methods. Apply the table below. Follow the project's additional requirements. Split by domain if required.
5. **Approval.** Give the requester the Markdown path, version, scope, exclusions, results and applicable evidence. Obtain the user's explicit approval. HTML is optional on request. Recheck approval coverage after changes. Apply Zafir reapproval rules.
6. **Phase 1.** Deliver the approved files and proposed row updates by ID. The integrator validates and commits Phase 1 separately on the integration branch. Confirm the published commit. Return to [Start](SKILL.md#start). Never admit a slice from a preparation branch.

| Lane | Impact map | Package when another person or agent implements | Independent pre-mortem |
|---|---|---|---|
| Lite | None | None | No |
| Local | Short | Items 1, 4 and 5 | No |
| Transversal | Full | All items | Yes, even without a handover |

Use Zafir's numbered delivery package. If the same lead prepares and implements, omit the handover package. A Transversal pre-mortem still requires an independent reviewer who neither prepared nor directed the specification. Resolve the findings before approval.
