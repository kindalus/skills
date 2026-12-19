# Governing context

## Purpose

The governing context is the set of requirements and constraints that each project decision must respect.

Apply the governing context throughout the development process, including short paths.

## Applicable requirements

The governing context includes:

- Previous decisions that remain applicable.
- Domain rules.
- Project policies.
- Contractual obligations.
- Security requirements.
- Data integrity requirements.
- Architectural constraints.
- Applicable laws.

## Sources

Identify the applicable requirements in the following sources:

- Repository instructions.
- Project specifications.
- Project documentation.
- Project wiki, when available.
- Existing code.
- Additional sources that the user provides or identifies.

Existing code provides evidence of current behaviour.

Do not assume that existing behaviour is correct. Verify it against the applicable requirements.

## Consultation

At [Step 1](PLANNING.md#step-1--governing-context-check), identify the sources that apply to the requested work.

Before each decision:

1. Identify the requirements that can affect the decision.
2. Consult the relevant sources.
3. If the project has a wiki, consult the relevant wiki pages.
4. Verify that the proposed decision satisfies the applicable requirements.

If two requirements conflict, apply [Precedence and exceptions](PRECEDENCE.md#precedence-and-exceptions).

## Missing information

If a required source is missing:

1. Identify the missing source.
2. Ask the user to provide it or identify its location.
3. Identify the decisions and work that depend on it.
4. Stop the affected work.
5. Continue independent work when the applicable procedure permits it.

Do not assume the contents of a missing source.

Do not bypass a mandatory entry condition or exit condition.

Record the blocker in the register when the applicable procedure requires it.

Resume the affected work when the required information becomes available and the applicable conditions are satisfied.

## Decisions and deliberations

A **decision** states what the project has agreed to do.

A **deliberation** describes the alternatives considered, their consequences and the reasons for the decision.

A deliberation is durable if it helps a future reader understand a decision, a constraint or a rejected alternative, or avoid repeating an analysis.

Record each required decision in the authoritative document for that decision.

### Projects with a wiki

- Record durable deliberations in the wiki.
- Link the applicable specification to the wiki page.
- Link the wiki page to the authoritative decision.
- Keep the authoritative decision in its designated document.

### Projects without a wiki

- Record the decision in its designated document.
- Include the information necessary to understand the decision.
- Do not create a wiki automatically.

## Wiki management

When `docs/wiki/` exists:

- Use the `llm-wiki` skill to manage the wiki.
- Follow the schema in `docs/wiki/wiki-schema.md`.
- Follow this development process to manage project specifications.

Only the user may change files in `docs/wiki/raw/`.
