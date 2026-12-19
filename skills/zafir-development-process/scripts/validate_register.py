#!/usr/bin/env python3
"""Check a Zafir version 3 register against REGISTER-SCHEMA.md.

Run python3 validate_register.py [REGISTER] [--current]
The default path is docs/specs/STATUS.json. The script only reads the register.

Use --current after you confirm that the current Zafir rules apply.
By default, additional profile checks produce warnings. Existing errors
remain errors. Invalid JSON and malformed versions are always errors.
Neither mode migrates data or verifies a custom compatibility profile.

Exit codes
    0  Automatic checks found no errors. Review warnings and finish the
       remaining checks before you confirm conformance.
    1  The script could not read the register or found a validation error.
    2  Invalid arguments or a register outside version 3. See MIGRATION.md.

For a compatibility profile, check the declared mappings separately.
For Z8, regenerate the aggregate before you run this script.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

DEFAULT_PATH = "docs/specs/STATUS.json"
TOP_LEVEL = ["schemaVersion", "title", "summary", "rules", "columns", "noteColumns", "table", "notes"]
ROW_REQUIRED = [
    "id", "name", "dependsOn", "components", "contexts", "spec", "implementation",
    "specifiable", "implementable", "assessments", "verification", "nextAction", "evidence",
]
FEATURE_REQUIRED = ["kind", "design", "architecture"]
SLICE_REQUIRED = ["kind", "feature", "tier", "parallelAllowed", "plannedFiles"]
OBJECT_FIELDS = [
    "spec", "implementation", "specifiable", "implementable", "assessments", "verification",
    "evidence", "design", "architecture", "placeholders",
]
LIST_FIELDS = ["dependsOn", "components", "contexts", "areas"]
DEFAULT_ENUMS = {
    "spec": ["proposed", "approved", "blocked", "n/a"],
    "implementation": ["not-started", "blocked", "done", "won't-do"],
    "verification": ["undefined", "defined", "passed", "failed"],
    "assessments": ["not-required", "pending", "resolved", "blocked"],
    "design": ["proposed", "approved", "deferred"],
    "architecture": ["not-yet-created", "consistent", "pending-change", "changed-and-approved"],
    "kind": ["feature", "slice", "investigation"],
    "tier": ["business", "security", "infrastructure"],
}
TERMINAL = {"done", "won't-do"}
GLOB_CHARS = set("*?[]{}")
NOT_CHECKED = [
    "Manual review (I5, I6, I9–I12, Z1, Z4, Z6): check the meaning of qualifiers, "
    "reasons, evidence and decisions. Verify approvals, dependencies and execution order.",
    "Git history (I16, Z3 and Z7 when applicable): verify register updates, phase commits, "
    "integration commits and combined-tree evidence.",
    "Z8 when applicable: compare the source partitions with the regenerated aggregate. "
    "Check the write procedure separately.",
    "Project rules: check custom fields, equivalent names and compatibility mappings.",
]


class Report:
    def __init__(self, current: bool = False) -> None:
        self.current = current
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def profile(self, rule: str, where: str, message: str) -> None:
        emit = self.error if self.current else self.warn
        emit(rule, where, message)

    def error(self, rule: str, where: str, message: str) -> None:
        self.errors.append(f"ERROR {rule} {where}: {message}")

    def warn(self, rule: str, where: str, message: str) -> None:
        self.warnings.append(f"WARN  {rule} {where}: {message}")


def state(row: dict, field: str) -> str | None:
    value = row.get(field)
    result = as_dict(value).get("state")
    return result if isinstance(result, str) else None


def text(value: object) -> str:
    return value.strip() if isinstance(value, str) else ""


# Malformed values are reported once by check_row_shape and read as empty elsewhere.
def as_dict(value: object) -> dict:
    return value if isinstance(value, dict) else {}


def as_list(value: object) -> list:
    return value if isinstance(value, list) else []


def declared_enums(columns: list) -> dict[str, list[str]]:
    enums = {key: list(values) for key, values in DEFAULT_ENUMS.items()}
    for column in columns:
        if not isinstance(column, dict):
            continue
        name = column.get("name")
        if not text(name):
            continue
        if isinstance(column.get("enum"), list):
            enums[name] = column["enum"]
        schema = column.get("objectSchema")
        if isinstance(schema, dict):
            inner = schema.get("*", schema)
            state_schema = inner.get("state") if isinstance(inner, dict) else None
            if isinstance(state_schema, dict) and isinstance(state_schema.get("enum"), list):
                enums[name] = state_schema["enum"]
    return enums


def valid_date(value: object) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def normalized_path(path: object) -> bool:
    if not isinstance(path, str) or not path or path.startswith(("/", "./")) or "\\" in path:
        return False
    parts = path.rstrip("/").split("/")
    return all(part not in ("", ".", "..") for part in parts)


def find_cycle(ids: set[str], deps: dict[str, list[str]]) -> list[str] | None:
    colour = {node: 0 for node in ids}
    stack: list[str] = []

    def visit(node: str) -> list[str] | None:
        colour[node] = 1
        stack.append(node)
        for dep in deps.get(node, []):
            if dep not in colour:
                continue
            if colour[dep] == 1:
                return stack[stack.index(dep):] + [dep]
            if colour[dep] == 0:
                found = visit(dep)
                if found:
                    return found
        stack.pop()
        colour[node] = 2
        return None

    for node in ids:
        if colour[node] == 0:
            found = visit(node)
            if found:
                return found
    return None


def check_document(register: dict, report: Report) -> dict:
    for field in ("title", "summary"):
        if not isinstance(register.get(field), str):
            report.profile("contract", "document", f"Use a string for `{field}`.")
    for index, rule in enumerate(as_list(register.get("rules"))):
        for key in ("id", "text"):
            if not text(as_dict(rule).get(key)):
                report.profile("contract", f"rules[{index}]", f"Supply a non-empty `{key}`.")
    schemas = {}
    for group in ("columns", "noteColumns"):
        fields = schemas[group] = {}
        for index, descriptor in enumerate(as_list(register.get(group))):
            where = f"{group}[{index}]"
            column = as_dict(descriptor)
            for key in ("name", "label", "description", "type"):
                if not text(column.get(key)):
                    report.profile("contract", where, f"Supply a non-empty string for `{key}`.")
            if not isinstance(column.get("required"), bool):
                report.profile("contract", where, "Use a boolean for `required`.")
            name = column.get("name")
            if not text(name):
                continue
            if name in fields:
                report.profile("contract", where, f"Duplicate column `{name}`.")
            fields[name] = column
    return schemas


def check_fields(entry: dict, fields: dict, where: str, report: Report) -> None:
    for key, column in fields.items():
        if column.get("required") is True and key not in entry:
            report.profile("contract", where, f"Missing declared field `{key}`.")
    for key, value in entry.items():
        if key not in fields:
            report.profile("contract", where, f"Declare `{key}` in the applicable column list.")
            continue
        kind = fields[key].get("type")
        if kind == "date":
            if not (key == "date" and where.startswith("notes[")) and not valid_date(value):
                report.profile("I14", where, f"Use YYYY-MM-DD for `{key}`.")
        elif kind == "array<string>":
            if not isinstance(value, list) or any(not text(item) for item in value):
                report.profile("contract", where, f"Use an array of non-empty strings for `{key}`.")
        elif ((kind == "string" and not isinstance(value, str))
              or (kind == "boolean" and not isinstance(value, bool))
              or (kind == "object" and not isinstance(value, dict))):
            report.profile("contract", where, f"Expected {kind} for `{key}`.")


def check_evidence(row: dict, where: str, report: Report) -> None:
    evidence = as_dict(row.get("evidence"))
    for field in ("commits", "tests", "specs", "reviews", "browser"):
        if field == "browser" and field not in evidence:
            continue
        entries = evidence.get(field)
        if not isinstance(entries, list):
            report.profile("contract", where, f"Supply an array for `evidence.{field}`.")
            continue
        for index, item in enumerate(entries):
            structured = field in ("reviews", "browser") and isinstance(item, dict) and bool(item)
            if not text(item) and not structured:
                report.profile("I9", where, f"Check the reference in `evidence.{field}[{index}]`.")


def check_row_shape(row: dict, where: str, enums: dict, report: Report) -> None:
    for field in ROW_REQUIRED:
        if field not in row:
            report.error("contract", where, f"missing required field `{field}`")
    kind = row.get("kind")
    required = FEATURE_REQUIRED if kind == "feature" else SLICE_REQUIRED
    for field in required:
        if field not in row:
            report.error("zafir", where, f"missing Zafir field `{field}`")
    for field in OBJECT_FIELDS:
        if field in row and not isinstance(row[field], dict):
            report.error("contract", where, f"`{field}` is not an object")
    for field in LIST_FIELDS:
        if field in row and not isinstance(row[field], list):
            report.error("contract", where, f"`{field}` is not a list")
    if isinstance(row.get("assessments"), dict) and "governingContext" not in row["assessments"]:
        report.error("zafir", where, "missing required assessment `governingContext`")

    check_evidence(row, where, report)
    context = as_dict(as_dict(row.get("assessments")).get("governingContext"))
    if context.get("state") == "not-required":
        report.profile("zafir", where, "The governingContext assessment is mandatory.")
    elif state(row, "spec") == "approved" and context.get("state") != "resolved":
        report.profile("zafir", where, "Resolve governingContext before specification approval.")
    if context.get("state") == "resolved":
        refs = as_list(context.get("references"))
        if not refs or not all(text(ref) for ref in refs):
            report.profile("zafir", where, "Supply governingContext.references for the resolved assessment.")

    # I4: states belong to the declared enums.
    for field in ("spec", "implementation", "verification", "design", "architecture"):
        value = state(row, field)
        if field in row and value not in enums[field]:
            report.error("I4", where, f"`{field}.state` = {value!r} not in {enums[field]}")
    for name, assessment in as_dict(row.get("assessments")).items():
        value = assessment.get("state") if isinstance(assessment, dict) else None
        if value not in enums["assessments"]:
            report.error("I4", where, f"`assessments.{name}.state` = {value!r} not in {enums['assessments']}")
    for field in ("kind", "tier"):
        if field in row and row[field] not in enums[field]:
            report.error("I4", where, f"`{field}` = {row[field]!r} not in {enums[field]}")

    # I13: components and contexts use declared vocabularies.
    for field in ("components", "contexts"):
        allowed = enums.get(field)
        values = row.get(field)
        if not isinstance(values, list):
            continue
        if allowed is None:
            report.profile("I13", where, f"no declared vocabulary for `{field}`")
            continue
        for value in values:
            if value not in allowed:
                report.error("I13", where, f"`{field}` value {value!r} not declared")

    # I14: dates; an approved spec carries its approval date.
    for field in ("spec", "implementation", "design", "architecture"):
        value = row.get(field)
        if isinstance(value, dict) and "decidedOn" in value and not valid_date(value["decidedOn"]):
            report.error("I14", where, f"`{field}.decidedOn` = {value['decidedOn']!r} is not YYYY-MM-DD")
    if state(row, "spec") == "approved" and "decidedOn" not in as_dict(row.get("spec")):
        report.error("contract", where, "`spec` approved without `decidedOn`")

    # Verification `defined` records its tests and commands; a slice keeps them once `passed`.
    verification = as_dict(row.get("verification"))
    if state(row, "verification") == "defined" or (state(row, "verification") == "passed" and row.get("kind") != "feature"):
        for field in ("tests", "commands"):
            if not as_list(verification.get(field)):
                report.error("contract", where, f"`verification` {verification.get('state')} without `{field}`")


def check_readiness(row: dict, where: str, by_id: dict, report: Report) -> None:
    impl = state(row, "implementation")
    specifiable = as_dict(row.get("specifiable"))
    implementable = as_dict(row.get("implementable"))

    # I12: every negative readiness has a reason.
    for name, gate in (("specifiable", specifiable), ("implementable", implementable)):
        if not isinstance(gate.get("value"), bool):
            report.profile("contract", where, f"Use a boolean for `{name}.value`.")
        if impl in TERMINAL and gate.get("value") is not False and not (impl == "done" and name == "implementable"):
            report.profile("I7", where, f"Set `{name}.value` to false for {impl}.")
        if gate.get("value") is False and not text(gate.get("reason")):
            report.error("I12", where, f"`{name}` is false without a reason")

    # I6: implementable=true satisfies every implementation gate.
    if implementable.get("value") is True:
        if state(row, "spec") not in ("approved", "n/a"):
            report.error("I6", where, "implementable but spec is not approved or n/a")
        for dep in as_list(row.get("dependsOn")):
            if isinstance(dep, str) and dep != row.get("id") and dep in by_id and state(by_id[dep], "implementation") != "done":
                report.error("I6", where, f"implementable but dependency {dep} is not done")
        for name, assessment in as_dict(row.get("assessments")).items():
            if isinstance(assessment, dict) and assessment.get("state") not in ("resolved", "not-required"):
                report.error("I6", where, f"implementable but assessment {name} is {assessment.get('state')!r}")
        if state(row, "verification") not in ("defined", "passed"):
            report.error("I6", where, "implementable but verification is not defined or passed")
        if impl != "not-started":
            report.error("I6", where, f"implementable but implementation is {impl!r}")
        if row.get("kind") == "feature":
            report.error("zafir", where, "feature rows are never implementable (close them in Step 6)")

    if impl == "done":
        evidence = as_dict(row.get("evidence"))
        if implementable.get("value") is not False:
            report.error("I7", where, "done but implementable is not false")
        if state(row, "verification") != "passed":
            report.error("I8", where, "done but verification is not passed")
        if not evidence.get("commits"):
            report.error("I9", where, "done without an immutable revision in `evidence.commits`")
        if not evidence.get("tests"):
            report.error("I9", where, "done without test evidence in `evidence.tests`")
    action = row.get("nextAction")
    if impl not in TERMINAL and text(action) in ("", "None"):
        report.profile("contract", where, "Describe the next action in `nextAction`.")
    if impl in TERMINAL and text(action) == "None" and action != "None":
        report.profile("contract", where, "Set `nextAction` to the exact string 'None'.")
    if impl in TERMINAL and text(action) != "None":
        report.error("contract", where, f"terminal item has nextAction {row.get('nextAction')!r}, expected 'None'")


def check_blockers(row: dict, where: str, noted: set[str], report: Report) -> None:
    blocked = [f for f in ("spec", "implementation") if state(row, f) == "blocked"]
    blocked += [f"assessments.{n}" for n, a in as_dict(row.get("assessments")).items()
                if isinstance(a, dict) and a.get("state") == "blocked"]
    for field in blocked:
        obj = (as_dict(row.get("assessments")).get(field.split(".", 1)[1])
               if field.startswith("assessments.") else row.get(field))
        if text(as_dict(obj).get("qualifier")):
            continue
        # Earlier rules permitted a separate explanation.
        alternate = (any(text(as_dict(row.get(key)).get("qualifier")) for key in ("spec", "implementation"))
                     or text(as_dict(row.get("implementable")).get("reason"))
                     or text(row.get("nextAction")) not in ("", "None"))
        emit = report.profile if alternate else report.error
        emit("I10", where, f"Record the blocker in `{field}.qualifier`.")
    if state(row, "implementation") == "won't-do":
        if not text(as_dict(row.get("implementation")).get("qualifier")):
            if row["id"] not in noted:
                report.error("I11", where, "Record the decision or successor for won't-do.")
            else:
                report.warn("I11", where, "Read the linked note. Verify the decision or successor and its date.")


def check_zafir_row(row: dict, where: str, by_id: dict, report: Report) -> None:
    kind = row.get("kind")
    if kind == "feature":
        if as_dict(row.get("implementable")).get("reason") != "features close in Step 6":
            report.profile("zafir", where, "Set implementable.reason to 'features close in Step 6'.")
        if row.get("dependsOn"):
            report.profile("zafir", where, "Use an empty `dependsOn` array for a feature.")
        if "areas" in row:
            report.profile("areas", where, "Remove `areas` from the feature.")
    if kind in ("slice", "investigation"):
        feature = row.get("feature")
        owner = by_id.get(feature) if isinstance(feature, str) else None
        if owner is None or owner.get("kind") != "feature":
            report.error("zafir", where, f"owning feature {feature!r} is not a feature row")
        elif not re.fullmatch(re.escape(feature) + r"-(?!0+$)[0-9]{2,}", row["id"]):
            report.profile("zafir", where, f"id does not follow `{feature}-NN`")
        if feature in as_list(row.get("dependsOn")):
            report.error("zafir", where, "depends on its own feature row")

        # Z6: permission and envelope.
        parallel = row.get("parallelAllowed")
        planned = row.get("plannedFiles")
        if "parallelAllowed" in row and not isinstance(parallel, bool):
            report.error("Z6", where, "`parallelAllowed` is not a boolean")
        if "plannedFiles" in row and not isinstance(planned, list):
            report.error("Z6", where, "`plannedFiles` is not a list")
        if parallel is True and isinstance(planned, list):
            if not planned:
                report.error("Z6", where, "parallelAllowed with empty `plannedFiles`")
            paths = [path for path in planned if isinstance(path, str)]
            if len(set(paths)) != len(paths):
                report.error("Z6", where, "duplicate paths in `plannedFiles`")
            for path in planned:
                if not normalized_path(path) or str(path).endswith("/"):
                    report.error("Z6", where, f"`plannedFiles` path {path!r} is not normalized")
                if isinstance(path, str) and re.match(r"^[A-Za-z]:/", path):
                    report.profile("Z6", where, f"Use a repository-relative path in plannedFiles: {path!r}.")
                if GLOB_CHARS & set(str(path)):
                    report.error("Z6", where, f"`plannedFiles` path {path!r} is a glob")
        for area in as_list(row.get("areas")):
            if isinstance(area, str) and ("//" in area or re.match(r"^[A-Za-z]:", area)):
                report.profile("areas", where, f"Use a normalised repository-relative path in `areas`: {area!r}.")
            if isinstance(area, str) and GLOB_CHARS.intersection(area):
                report.profile("areas", where, f"Remove the glob pattern from `areas` entry {area!r}.")
            if not normalized_path(area) or not str(area).endswith("/"):
                report.error("areas", where, f"area {area!r} must be a normalized directory ending in /")

        # Z3: done requires base, a recorded review, and base in the evidence.
        if state(row, "implementation") == "done":
            evidence = as_dict(row.get("evidence"))
            if not row.get("base"):
                report.error("Z3", where, "done without `base`")
            elif row["base"] not in as_list(evidence.get("commits")):
                report.error("Z3", where, "`base` is not in `evidence.commits`")
            if not evidence.get("reviews"):
                report.error("Z3", where, "done without a recorded review in `evidence.reviews`")

    placeholders = as_dict(row.get("placeholders"))
    for entry in as_list(placeholders.get("introduces")):
        name = entry.get("name") if isinstance(entry, dict) else None
        if not text(name):
            report.error("placeholders", where, "introduced placeholder without a name")
            continue
        for field in ("standsInFor", "livesAt", "security"):
            if field not in entry:
                report.error("placeholders", where, f"placeholder {name!r} lacks `{field}`")
        if not entry.get("replacedBy"):
            report.warn("placeholders", where, f"placeholder {name!r} has no `replacedBy` (a finding)")
    for field in ("introduces", "reuses", "replaces", "kept"):
        if field in placeholders and not isinstance(placeholders[field], list):
            report.error("placeholders", where, f"`placeholders.{field}` is not a list")
    for field in ("reuses", "replaces"):
        for value in as_list(placeholders.get(field)):
            if not isinstance(value, str):
                report.error("placeholders", where, f"`placeholders.{field}` holds a non-name {value!r}")
    for entry in as_list(placeholders.get("kept")):
        if not isinstance(entry, dict) or not text(entry.get("name")) or not text(entry.get("decision")):
            report.error("Z4", where, f"kept placeholder {entry!r} needs `name` and `decision`")


def active_placeholders(rows: list[dict], report: Report) -> dict[str, tuple[dict, dict]]:
    introduced = {}
    for row in rows:
        for entry in as_list(as_dict(row.get("placeholders")).get("introduces")):
            if isinstance(entry, dict) and isinstance(entry.get("name"), str) and entry["name"]:
                if entry["name"] in introduced:
                    report.profile("placeholders", row["id"], f"Duplicate placeholder name {entry['name']!r}.")
                introduced[entry["name"]] = (row, entry)
    replaced = {
        name
        for row in rows
        if state(row, "implementation") == "done"
        for name in as_list(as_dict(row.get("placeholders")).get("replaces"))
        if isinstance(name, str)
    }
    kept = {
        entry.get("name")
        for row in rows
        for entry in as_list(as_dict(row.get("placeholders")).get("kept"))
        if isinstance(entry, dict) and isinstance(entry.get("name"), str)
    }
    return {name: value for name, value in introduced.items() if name not in replaced and name not in kept}


def validate(register: dict, report: Report) -> None:
    for key in TOP_LEVEL:
        if key not in register:
            report.error("contract", "document", f"missing top-level field `{key}`")
    for key in ("rules", "columns", "noteColumns", "table", "notes"):
        if key in register and not isinstance(register[key], list):
            report.error("contract", "document", f"`{key}` is not a list")
    schemas = check_document(register, report)
    table = as_list(register.get("table"))
    for index, row in enumerate(table):
        if not isinstance(row, dict):
            report.error("contract", f"table[{index}]", "row is not an object")
    notes = as_list(register.get("notes"))
    enums = declared_enums(as_list(register.get("columns")))
    for field in ("components", "contexts"):
        for value in enums.get(field) or []:
            if isinstance(value, str) and value.startswith("<"):
                report.warn("I13", "columns", f"`{field}` vocabulary still holds the template value {value!r}")

    # I1: unique ids.
    by_id: dict[str, dict] = {}
    for index, row in enumerate(table):
        if not isinstance(row, dict):
            continue
        check_fields(row, schemas["columns"], f"table[{index}] {text(row.get('id'))}", report)
        row_id = row.get("id")
        if not text(row_id):
            report.error("I1", f"table[{index}]", "row without an id")
            continue
        if row_id in by_id:
            report.error("I1", row_id, "duplicate id")
        by_id[row_id] = row

    # I15 and the note contract; verify decision content separately (I11).
    item_fields = ["items"]
    if "slices" in schemas["noteColumns"]:
        item_fields.append("slices")
    noted: set[str] = set()
    for index, note in enumerate(notes):
        where = f"notes[{index}]"
        if not isinstance(note, dict):
            report.error("contract", where, "note is not an object")
            continue
        check_fields(note, schemas["noteColumns"], where, report)
        for field in ("title", "body"):
            if not text(note.get(field)):
                report.error("contract", where, f"note lacks `{field}`")
        if "date" in note and not valid_date(note["date"]):
            report.error("I14", where, f"date {note['date']!r} is not YYYY-MM-DD")
        for item_field in item_fields:
            if item_field in note and not isinstance(note[item_field], list):
                report.error("contract", where, f"`{item_field}` is not a list")
            for item in as_list(note.get(item_field)):
                if not isinstance(item, str):
                    report.error("I15", where, f"references a non-id {item!r}")
                    continue
                if item not in by_id:
                    report.error("I15", where, f"references unknown id {item!r}")
                noted.add(item)

    # I2 and I3: dependencies.
    deps = {}
    for row_id, row in by_id.items():
        deps[row_id] = [d for d in as_list(row.get("dependsOn")) if isinstance(d, str)]
        for dep in deps[row_id]:
            if dep == row_id:
                report.error("I2", row_id, "depends on itself")
            elif dep not in by_id:
                report.error("I2", row_id, f"dependency {dep!r} does not exist")
    cycle = find_cycle(set(by_id), deps)
    if cycle:
        report.error("I3", cycle[0], "dependency cycle " + " -> ".join(cycle))

    numbers = {}
    for row_id, row in by_id.items():
        check_row_shape(row, row_id, enums, report)
        check_readiness(row, row_id, by_id, report)
        check_blockers(row, row_id, noted, report)
        check_zafir_row(row, row_id, by_id, report)
        if row.get("kind") in ("slice", "investigation"):
            owner, _, number = row_id.rpartition("-")
            if owner == row.get("feature") and number.isdecimal():
                key = (owner, number.lstrip("0"))
                if key in numbers:
                    report.profile("zafir", row_id, f"Number already used by {numbers[key]}.")
                numbers[key] = row_id

    # Z2: at most one pending architecture change.
    pending = [r["id"] for r in by_id.values() if r.get("kind") == "feature" and state(r, "architecture") == "pending-change"]
    if len(pending) > 1:
        report.error("Z2", ", ".join(pending), "more than one feature with architecture pending-change")

    # Z5 (and Z4 through it): a done feature has closed slices and no undecided active placeholder.
    active = active_placeholders(list(by_id.values()), report)
    for feature in (r for r in by_id.values() if r.get("kind") == "feature" and state(r, "implementation") == "done"):
        for row in by_id.values():
            if row.get("feature") == feature["id"] and state(row, "implementation") not in TERMINAL:
                report.error("Z5", feature["id"], f"done while slice {row['id']} is {state(row, 'implementation')!r}")
        for name, (owner, entry) in active.items():
            if owner.get("feature") == feature["id"]:
                rule = "Z4" if entry.get("security") else "Z5"
                report.error(rule, feature["id"], f"done with active placeholder {name!r} not kept by decision")


NUMBER = r"(?:0|[1-9][0-9]*)"
PRE = rf"(?:{NUMBER}|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
VERSION = re.compile(
    rf"({NUMBER})\.{NUMBER}\.{NUMBER}(?:-{PRE}(?:\.{PRE})*)?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)


def unique_keys(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def reject_constant(token: str):
    raise ValueError(f"Invalid JSON number: {token}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("register", nargs="?", default=DEFAULT_PATH)
    parser.add_argument("--current", action="store_true", help="Apply current Zafir requirements as errors.")
    args = parser.parse_args(argv[1:])
    path = Path(args.register)
    try:
        register = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys, parse_constant=reject_constant)
    except (OSError, ValueError) as exc:
        print(f"cannot read {path}: {exc}", file=sys.stderr)
        return 1
    if not isinstance(register, dict):
        print(f"{path}: expected a JSON object.", file=sys.stderr)
        return 1
    version = register.get("schemaVersion")
    match = VERSION.fullmatch(version) if isinstance(version, str) else None
    if not match:
        print(f"{path}: invalid schemaVersion {version!r}. Use semantic versioning.", file=sys.stderr)
        return 1
    if match[1] != "3":
        print(f"{path}: schemaVersion {version!r} is outside version 3. Check MIGRATION.md.")
        return 2
    report = Report(args.current)
    try:
        validate(register, report)
    except (AttributeError, KeyError, TypeError, ValueError) as exc:
        report.error("contract", "document", f"invalid data stopped validation ({exc!r}). Correct the data and run the check again.")
    for line in report.errors + report.warnings:
        print(line)
    print("Complete these checks separately:")
    for task in NOT_CHECKED:
        print(f"  - {task}")
    print(f"{path}: {len(report.errors)} error(s), {len(report.warnings)} warning(s).")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
