# Terms

Each term has one meaning throughout this skill.

## Work structure

| Term | Definition |
| --- | --- |
| **Project** | The software and the work that this process governs. See [Profile](SPEC-LAYOUT.md#profile-and-architecture-style). |
| **Feature** | A capability that meets a user or business need. See [Step 2](PLANNING.md#step-2--brainstorm). |
| **Slice** | A unit of work that delivers one complete path of observable behaviour. See [Slice discipline](SLICE-DISCIPLINE.md#iterative-and-incremental-without-exception). |
| **Investigation slice** | A time-limited investigation that produces a decision, a contract or a measured fact. See [Slice ordering](SLICE-DISCIPLINE.md#slice-ordering). |
| **Dependency chain** | A sequence of slices in which each slice after the first depends on an earlier slice. See [Step 4](PLANNING.md#step-4--plan-cut-into-slices). |

## Process structure

| Term | Definition |
| --- | --- |
| **Step** | A numbered part of the process. Steps run from 0 to 6. Step 3 includes 3.1 and 3.2. Step 5 includes 5.1 to 5.7. |
| **Resume point** | The first incomplete action from which previously started work can continue. See [Determine the resume point](SKILL.md#04-determine-the-resume-point). |
| **Execution plan** | The sequence of planned actions, verification checks and commits for a request. See [Present the execution plan](SKILL.md#06-present-the-execution-plan). |
| **Blocker** | A condition that prevents further progress when no valid autonomous action remains. See [P4. Goal-Driven Execution](PRINCIPLES.md#p4-goal-driven-execution). |
| **Stage** | One of three parts of Step 5.5. In Stage 1 of Step 5.5, plan the work. In Stage 2 of Step 5.5, write the tests. In Stage 3 of Step 5.5, make the tests pass. |
| **Green step** | A change in Stage 3 of Step 5.5 that makes one failing test or a small group of related failing tests pass. See [Stage 3 of Step 5.5](IMPLEMENTATION.md#stage-3--turn-the-tests-green-one-at-a-time). |
| **Phase** | A label that identifies the purpose of a slice commit. The values are `1`, `2`, `3` and `integration`. See [Commit phases of a slice](SPEC-LAYOUT.md#commit-phases-of-a-slice). |
| **Commit marker** | An instruction in a procedure that specifies when to create a commit and what it must contain. See [Commit timing](STANDING-RULES.md#commit-timing). |
| **Commit trailer** | A structured field at the end of a Git commit message that records additional information. See [Commit identification](STANDING-RULES.md#commit-identification). |

## Classification

| Term | Definition |
| --- | --- |
| **Request type** | The classification that determines which procedure applies to a request. See [Request classification](CLASSIFICATION.md#request-classification). |
| **Lane** | The classification that determines the preparation and review requirements for a slice. See [Slice classification](CLASSIFICATION.md#slice-classification). |
| **Short path** | A procedure that replaces specific steps of the standard development process for an eligible request. See [Short paths](SHORT-PATHS.md). |
| **Tier** | A group used to order slices. The tiers are business, security and infrastructure. See [Slice ordering](SLICE-DISCIPLINE.md#slice-ordering). |
| **Class** | A category of pre-authorised amendments. The categories are M1, M2, M3 and any additional classes the project lists. See [Mechanical amendment classes](IMPLEMENTATION.md#mechanical-amendment-classes). |
| **Profile** (project profile) | The set of process rules that applies to a project. Each project has one active profile, `full` or `lite`. The profile can change. See [Profile and architecture style](SPEC-LAYOUT.md#profile-and-architecture-style). |
| **Architecture style** | A set of principles and constraints that determines how to organise the software. See [Architecture style](SPEC-LAYOUT.md#architecture-style). |
| **Precedence** | The priority that determines which instruction applies when two instructions conflict. See [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions). |
| **Hard constraint** | A mandatory requirement that the user cannot waive. See [Hard constraints](PRECEDENCE.md#hard-constraints). |
| **Technical limitation** | A technical condition that prevents a specific action but may permit another solution. See [Technical limitations](PRECEDENCE.md#technical-limitations). |
| **Exception** | An authorised departure from an applicable process rule. See [Exception records](PRECEDENCE.md#exception-records). |

## Specification

| Term | Definition |
| --- | --- |
| **Project architecture** | The structure, constraints and common rules of a software project. See [Project architecture](SPEC-LAYOUT.md#project-architecture). |
| **Feature design** | The description of how a feature fits into the project architecture. See [Feature design](SPEC-LAYOUT.md#feature-design). |
| **Cross-cutting convention** | A project rule that applies to multiple modules, features or slices. See [Cross-cutting conventions](SPEC-LAYOUT.md#cross-cutting-conventions). |
| **Architecture change** | A change to the approved structure, constraints or common rules of a project. See [Architecture changes](SPEC-LAYOUT.md#architecture-changes). |
| **Decision** | What the project has agreed to do. See [Decisions and deliberations](GOVERNING-CONTEXT.md#decisions-and-deliberations). |
| **Deliberation** | The alternatives considered, their consequences and the reasons for the decision. See [Decisions and deliberations](GOVERNING-CONTEXT.md#decisions-and-deliberations). |
| **Slug** | A short, machine-readable name used in file names, directory names and identifiers. See [Naming conventions](SPEC-LAYOUT.md#naming-conventions). |
| **Slice number** | A permanent number that identifies a slice within its feature. See [Slice numbering](SPEC-LAYOUT.md#slice-numbering). |
| **Slice spec** | The document that defines the scope and requirements of a slice. It also records implementation details as work progresses. See [Slice spec contents](SPEC-LAYOUT.md#slice-spec-contents). |
| **Success condition** | A verifiable requirement that the slice must meet. See [5.4](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios). |
| **Acceptance scenario** | A concrete example of observable behaviour. It specifies an initial state, an action and an expected result. Scenarios can come from success conditions, governing context or findings within scope during implementation. See [5.4](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios). |
| **Derived scenario** | An additional acceptance scenario identified during implementation that remains within the approved scope. See [Derived scenarios](SPEC-LAYOUT.md#derived-scenarios). |
| **Dependency contract** | An interface that defines the behaviour a consumer requires from a dependency. See [Contracts and placeholders](SLICE-DISCIPLINE.md#contracts-and-placeholders). |

## Preparation

| Term | Definition |
| --- | --- |
| **Impact map** | A record of what a slice can affect, including code, tests, interfaces and database objects. See [Impact map](PREPARATION.md#impact-map). |
| **Delivery package** | The information an implementer needs when another person or agent prepared the slice. See [Delivery package](PREPARATION.md#delivery-package). |

## Verification

| Term | Definition |
| --- | --- |
| **Gate** | The complete set of applicable checks. Run each check with the actual command the repository specifies. See [Verification requirements](STANDING-RULES.md#verification-requirements). |
| **Guard** | A check that detects a violation of a requirement. See [Test integrity](STANDING-RULES.md#test-integrity). |
| **Pin** | A guard that compares an observed value with a fixed reference value. See [Prefer behaviour tests](STANDING-RULES.md#prefer-behaviour-tests). |
| **Assertion** | A statement in a test that verifies an expected condition. See [Protect existing tests](STANDING-RULES.md#protect-existing-tests). |
| **Contract skeleton** | The declarations and fail-closed implementations required to compile and test a new interface before its behaviour is implemented. See [Commit sequence](SPEC-LAYOUT.md#commit-sequence). |
| **Test plumbing** | The supporting code that allows a test to prepare its inputs or observe the result of the target operation. See [Commit sequence](SPEC-LAYOUT.md#commit-sequence). |
| **Seam** | A public interface where a test observes behaviour. Step 5.4 lists the seams for the slice. See [5.4](PREPARATION.md#54-agree-the-seams-then-define-the-acceptance-scenarios). |
| **Fail closed** | An unimplemented behaviour, constructor or target rule reports an explicit "not implemented" error. It has no side effects. It never returns a placeholder that indicates success. See [Stage 2 of Step 5.5](IMPLEMENTATION.md#stage-2--write-all-the-slices-tests-the-red). |
| **Placeholder** | The simplest adapter that satisfies the contract of an unavailable dependency. See [Contracts and placeholders](SLICE-DISCIPLINE.md#contracts-and-placeholders). |
| **Active placeholder** | A placeholder that has been introduced and has neither a completed replacement nor a recorded decision permitting its retention. See [Placeholders](ZAFIR-PROFILE.md#placeholders). |

## Integration

| Term | Definition |
| --- | --- |
| **Combined tree** | The complete repository content that results from merging the candidate changes with the integration branch. See [Integration queue](CONCURRENCY.md#integration-queue). |
| **Verified tree** | The repository content on which the gate passed. See [Reuse of verification evidence](STANDING-RULES.md#reuse-of-verification-evidence). |
| **Base** | The commit where the slice branch starts. The register stores its identifier in `base`. Normally, this is the Phase 1 commit. If a `lite` project combines Phase 1 with the first Phase 2 commit, the parent of that commit is the base. See [Lite project](SHORT-PATHS.md#lite-project). |
| **Envelope** | A forecast of the paths (`plannedFiles`) and optional areas (`areas`) a slice may change. It reserves neither paths nor areas. See [Admission](CONCURRENCY.md#admission). |
| **Area** | A declared directory whose direct files are included in the envelope forecast. See [Areas](REGISTER-OPTIONS.md#areas). |
| **Envelope forecast** | The set of repository paths and applicable areas that a slice is expected to change. See [Envelope forecast](SPEC-LAYOUT.md#envelope-forecast). |
| **Work branch** | A branch dedicated to one slice, bug fix, trivial change or refactor. See [Branch ownership](STANDING-RULES.md#branch-ownership). |
| **Slice branch** | A work branch dedicated to one slice. See [Branch creation](STANDING-RULES.md#branch-creation). |
| **Batch branch** | A temporary branch that combines changes for verification and integration as a batch. See [Batches](CONCURRENCY.md#batches). |
| **Integration commit** | A commit that merges a work branch into the integration branch or a batch branch. See [Integration methods](STANDING-RULES.md#integration-methods). |
| **Integration branch** | The single branch that holds the authoritative register. It receives only trees that pass the gate. See [Integration queue](CONCURRENCY.md#integration-queue). |
| **Freshness check** | At admission, compare changes on the integration branch since approval with the envelope. If Phase 1 shares the first Phase 2 commit, use `base` as the starting point. For `full`, also compare the changes with the impact map. For `lite`, also compare them with the acceptance scenarios and approved seams. See [Just-in-time and freshness](PREPARATION.md#just-in-time-and-freshness) and [Lite project](SHORT-PATHS.md#lite-project). |
| **Concurrent execution** | The execution of two or more slices during overlapping periods. See [Concurrent execution](STANDING-RULES.md#concurrent-execution). |
| **Sequential execution** | The execution of one slice at a time. See [Default execution mode](STANDING-RULES.md#default-execution-mode). |
| **Execution capacity** | The maximum number of capacity units available for concurrent execution. See [Execution capacity](STANDING-RULES.md#execution-capacity). |
| **Capacity unit** | A unit that represents the share of execution capacity required by a slice. See [Execution capacity](STANDING-RULES.md#execution-capacity). |
| **Admission** | The decision that allows a prepared slice to enter execution. See [Admission](CONCURRENCY.md#admission). |

## Status management

| Term | Definition |
| --- | --- |
| **Register** | The project status record. Its default path is `docs/specs/STATUS.json`. The project can specify another path. See [Authority](STATUS-REGISTER.md#authority). |
| **Partitioned storage** | A storage method that distributes register information across multiple source files while maintaining one logical register. See [Partitioned storage](REGISTER-OPTIONS.md#partitioned-storage-z8). |
| **Aggregate register** | The complete register generated from partitioned source files. See [Partitioned storage](REGISTER-OPTIONS.md#partitioned-storage-z8). |
| **Register conformance** | The condition in which a register satisfies all applicable schema requirements. See [Register conformance](REGISTER-SCHEMA.md#register-conformance). |
| **Zafir profile** | The additional register fields and rules that apply when a project uses the Zafir development process. See [Zafir profile](ZAFIR-PROFILE.md#zafir-profile). |
| **Work item** | A unit of work recorded in the status register. In the Zafir profile, a work item is a feature, a slice or an investigation. See [Zafir extensions](REGISTER-SCHEMA.md#zafir-extensions). |
| **Row** | The JSON object in the `table` array that records the current information about one work item. See [Row contract](REGISTER-SCHEMA.md#row-contract). |
| **Note** | A historical record of an event, decision or change in the status register. See [Note contract](REGISTER-SCHEMA.md#note-contract). |
| **Readiness** | The result of evaluating whether specification or implementation work can start. See [Readiness gates](REGISTER-SCHEMA.md#readiness-gates). |
| **Terminal state** | An implementation state that indicates that the work item is complete or that no further work will be performed. See [Terminal states](REGISTER-SCHEMA.md#terminal-states). |
| **Document contract** | The rules that define the structure and required contents of the status register. See [Document contract](REGISTER-SCHEMA.md#document-contract). |
| **Column descriptor** | The definition of a field, including its name, purpose, data type and requirements. See [Column descriptors](REGISTER-SCHEMA.md#column-descriptors). |
| **Closed vocabulary** | The complete set of permitted values for a field. See [Closed vocabularies](REGISTER-SCHEMA.md#closed-vocabularies). |
| **Evidence** | Information that demonstrates what happened for a specific revision. See [Evidence rules](REGISTER-SCHEMA.md#evidence-rules). |
| **Evidence family** | A category of evidence that has a specific purpose in the status register. See [Evidence families](REGISTER-SCHEMA.md#evidence-families). |
| **Schema extension** | An addition to the structure, vocabulary or rules of a schema. See [Extension rules](REGISTER-SCHEMA.md#extension-rules). |
| **Backward-compatible change** | A change that preserves the validity and meaning of existing data. See [Schema version changes](REGISTER-SCHEMA.md#schema-version-changes). |
| **Evidence summary** | A concise record of a conclusion and the information necessary to verify it. See [Evidence contents](STANDING-RULES.md#evidence-contents). |
| **Reproducible evidence** | Evidence that can be obtained again by repeating a verification procedure. See [Reproducible evidence](STANDING-RULES.md#reproducible-evidence). |
| **Non-reproducible evidence** | Evidence that requires access to the original record for verification. See [Non-reproducible evidence](STANDING-RULES.md#non-reproducible-evidence). |
| **Completion** | The state in which all applicable requirements for an item are satisfied and recorded in the authoritative register. See [Integration and completion](STANDING-RULES.md#integration-and-completion). |
| **State transition** | A change from one permitted state to another. See [State transitions](REGISTER-SCHEMA.md#state-transitions). |
| **Provisional** | A state that requires confirmation on the integration branch before it becomes authoritative. See [Authority](STATUS-REGISTER.md#authority). |
| **Invariant** | A condition that must remain true for the register to be valid. See [Invariants](REGISTER-SCHEMA.md#invariants). |
| **Deterministic renderer** | A program that produces identical output bytes when given identical inputs. See [Slice presentation requirements](SPEC-LAYOUT.md#slice-presentation-requirements). |
| **Approved version** | The specific version of a document that the user explicitly approved. See [Version identification](SPEC-LAYOUT.md#version-identification). |
| **Authoritative** | A source is authoritative if it takes precedence over other versions of the same information. For status, the integration branch holds the authoritative register. Worker copies are provisional. For approval, the Markdown document takes precedence over the HTML presentation. See [Authority](STATUS-REGISTER.md#authority) and [Specification approval](SPEC-LAYOUT.md#specification-approval). |
