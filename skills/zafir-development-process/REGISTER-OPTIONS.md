# Opt-in options (schema 3.1.0)

[Status register schema](REGISTER-SCHEMA.md) · [Zafir profile](ZAFIR-PROFILE.md)

## Purpose

Schema version `3.1.0` supports three independent options.

| Option | Purpose | Declaration |
|---|---|---|
| `areas` | Extend the envelope forecast. | `columns` |
| Z7 | Use Git history as commit evidence. | `rules` |
| Z8 | Use partitioned register storage. | `rules` |

The schema version identifies the supported options.

The register declarations identify the adopted options.

## Option adoption

Adopt each option independently.

When adopting an option:

1. Obtain and record the applicable project decision.
2. Declare the corresponding column or rule.
3. Update the schema version when necessary.
4. Update the applicable validators and consumers in the same commit.
5. Verify that the register remains valid.

A new register created from the template already uses version `3.1.0` and includes Z7.

Follow [Opting into 3.1.0](MIGRATION.md#opting-into-310).

## Areas

The optional `areas` field extends the envelope forecast of a slice or investigation.

Each value identifies a directory.

Apply the following rules:

- Use a path relative to the repository root.
- Use a normalised path.
- End the path with `/`.
- Do not use glob patterns.
- Include only files directly inside the declared directory.

Example:

```json
{
  "plannedFiles": [
    "src/invoicing/Invoice.ts"
  ],
  "areas": [
    "src/invoicing/"
  ]
}
```

```text
src/invoicing/
 |
 +-- Invoice.ts          Included
 +-- Tax.ts              Included
 |
 +-- reports/
      +-- Summary.ts     Not included
```

A new file inside a declared area does not require additional approval solely because of its path.

Record and report each new path.

An area does not authorise a change to the approved behaviour or scope.

The `areas` field does not replace `plannedFiles` for Rule Z6.

Follow [Scope changes](IMPLEMENTATION.md#scope-changes).

## Git commit evidence (Z7)

Apply Rule Z7 when the register declares it.

Preserve commit identifiers recorded before adoption.

These identifiers remain valid evidence of earlier commits.

If the register does not declare Z7, follow [Registers without Z7](MIGRATION.md#registers-without-z7).

## Partitioned storage (Z8)

Z8 permits the project to store register information in separate files.

The project must maintain one logical register.

Declare the storage location and the script that generates the aggregate register.

```text
Source files
 |
 +-- Work item rows
 +-- Notes
 +-- Ordering information
 +-- Register definitions
          |
          v
 Aggregation script
          |
          v
      STATUS.json
          |
          +-- Queries
          +-- Validation
```

The aggregation script must:

- Produce identical output from identical inputs.
- Preserve one current row per work item.
- Merge rows by identifier.
- Preserve the approved execution priority.
- Preserve the order of notes.
- Preserve project-wide notes.
- Preserve notes that reference multiple work items.
- Preserve all applicable references.
- Prevent duplicate notes during aggregation.

Before switching to partitioned storage, prepare a reference register that includes the approved migration changes.

Generate the aggregate register from the partitioned files.

Verify that the aggregate register matches the reference register byte for byte or field for field.

Apply updates to the source files.

Generate the aggregate register after each applicable update.

Use the aggregate register for queries and validation.

Do not edit the aggregate register directly.

## Compatibility

Registers at version `3.0.0` remain valid.

Declared compatibility profiles remain valid.

Do not require the adoption of an option solely because a newer schema version supports it.

Follow [Compatibility profiles](MIGRATION.md#compatibility-profiles).
