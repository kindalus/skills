# Architecture recommendation: Domain-Driven Design

Domain-Driven Design (DDD) is optional. The user selects the architecture style independently of the project profile. See [Terms](TERMS.md#terms).

At [Step 3.1](PLANNING.md#31-project-architecture-docsspecsarchitecturemd), present this recommendation once per project. Explain why it fits or does not fit the project.

Skip the recommendation if the user already selected a style, selected `none` or decided to preserve the existing architecture. The user can request a new assessment at any time.

Record the choice at the top of `docs/specs/architecture.md`. Use `Architecture style:` followed by `DDD-lite`, `DDD`, another named style or `none`.

- If the user selects `none`, do not impose a style or report its absence as a finding.
- If the user adopts a style, add a `Decisions` entry. Apply the style at Step 5.5. Verify it at Step 5.7.
- Change an adopted style only through an approved decision or an explicit user instruction. Update the header and add a `Decisions` entry, including when the user replaces the style with `none`.

Obtain approval for each change to `architecture.md`. Follow [Profile and architecture style](SPEC-LAYOUT.md#profile-and-architecture-style) for existing projects and approval requirements.

## Ports for every I/O operation

A port is an interface for an input or output (I/O) operation.

At Step 3.1, recommend ports for database access, clocks, network access, files, random values and external services. At Step 5.5, prefer a port for each I/O operation. This guidance applies even when the user selects `none`.

Reuse a suitable existing interface. Do not change existing code solely to introduce a port.

When you use a port:

- Make domain and application code depend on the interface.
- Implement the interface in an adapter at the seam recorded in `architecture.md`.
- Use in-memory adapters in tests. Run the same [contract test suite](SLICE-DISCIPLINE.md#contracts-and-placeholders) against each implementation.

In DDD, repository interfaces are ports.

## When it fits

Use the first applicable row. Explain the recommendation using the project requirements.

| Condition | Recommendation |
|---|---|
| The project meets a full DDD criterion below. | Recommend `DDD`. |
| A `lite` project mainly creates, reads, updates and deletes simple records. The user identifies no underlying business rules. | Recommend `none`. |
| Other projects | Recommend `DDD-lite`. |

For simple record operations, the Four Agent Operating Principles, seams, contracts and acceptance tests usually suffice.

Recommend full DDD when at least one condition applies:

- The project has multiple bounded contexts or subdomains with distinct vocabularies.
- Different teams or systems must integrate their work.
- An invariant applies across aggregates.
- The new model needs protection from a legacy or external model.

## DDD-lite

Use one bounded context. A context map is optional.

Record the shared domain vocabulary in `CONTEXT.md`. Use the same terms in the code. Resolve missing terms with the user before using them.

| Layer | Responsibilities |
|---|---|
| Domain | Define entities, value objects, aggregates and repository interfaces. Enforce each invariant in its aggregate. |
| Application | Coordinate use cases through application services. Declare the event dispatcher interface and coordinate event delivery. |
| Infrastructure | Implement repository interfaces and the temporary event dispatcher. |

Keep framework, persistence, HTTP and user interface code outside the domain. Use adapters for persistence, HTTP, user interfaces and external services at the recorded seams. Keep controllers, handlers and command-line interfaces thin.

For each state change that matters to the business, the aggregate raises a domain event. Give the event a name in the past tense. Use event handlers for notifications, projections, integrations and changes to other aggregates. Do not trigger these effects directly inside the aggregate.

By default, use a synchronous in-memory dispatcher. Register its temporary adapter as a [placeholder](SLICE-DISCIPLINE.md#contracts-and-placeholders).

Plan an outbox, a broker or asynchronous delivery as infrastructure-tier slices. Do not implement them in the first slice that raises an event.

## Full DDD

Apply the DDD-lite rules within each bounded context. The following rules replace the single-context and optional-map provisions.

1. Name each bounded context. Create `CONTEXT-MAP.md` at the project root and one `CONTEXT.md` per context.
2. Record each relationship in the map and implement it as specified. Examples include shared kernel, customer/supplier, conformist, anti-corruption layer and published language.
3. Use aggregate boundaries as transaction boundaries.
4. Use domain events for all effects across aggregates or contexts. Translate each event at the context boundary it crosses.

## What adoption means in Step 5

Apply these checks only when the user adopts `DDD-lite` or `DDD`. For another adopted style, follow its recorded requirements.

### Step 5.5 — Implementation

- Keep all domain logic in the domain layer. Enforce invariants inside their aggregates.
- Raise domain events for business state changes. Use event handlers for side effects.
- Access infrastructure through domain interfaces. For event dispatch, use the interface declared in the application layer.
- For full DDD, follow the mapped relationship for each interaction between contexts.
- If a term is missing, unclear or inconsistent with the code, resolve it with the user. Update `CONTEXT.md` before you implement the affected behaviour.

### Step 5.7 — Review

Check the implementation against the adopted style. Verify that:

- Adapters, handlers and user interfaces contain no domain logic.
- The domain has no infrastructure dependencies.
- Event handlers perform the side effects. Aggregates do not perform them directly.
- The vocabulary in `CONTEXT.md` matches the code.
