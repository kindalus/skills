#!/usr/bin/env python3
"""Replace or append JSON records by ID. Preview the changes before writing.

TARGET contains the destination list. SOURCE can contain the same list path,
a list of records or one record. Use UTF-8 JSON files.

Each matching source record replaces the complete target record.
An omitted field is removed unless --keep preserves it. For a matched row,
--keep preserves the target value or its absence. New rows retain source values.
Existing rows keep their positions. New rows follow them in source order.

Only the selected list changes. Merging table does not add source notes,
recompute readiness or validate the register. For a register, work on a copy.
Reconcile notes, recompute readiness and validate the copy before publication.

Use text or numeric IDs. Do not mix numeric IDs with equivalent text IDs.
Use --protect-register for a Zafir table with string IDs. This mode preserves
scheduling fields on matched rows. It rejects missing required fields, omitted
top-level row fields and loss of existing evidence entries. It does not protect
other nested values. Inspect the diff. Use the general mode for intentional
field removal only after checking the complete replacement row.

Example:
    python3 json_merge_by_id.py candidate.json rows.json --protect-register

With --protect-register, use --show-affected to list IDs for readiness checks.
This read-only mode prints a JSON array instead of the diff. It follows dependsOn
in the proposed table. It cannot detect changes outside the rows or grant admission.

The preview shows changed lines after serialisation and a summary.
A warning indicates that writing could also reformat the file.
Use --write to replace TARGET atomically if its serialised contents change.

Exit codes:
    0  The preview or update succeeded, including no change.
    1  Input or file operation error.
    2  Invalid command arguments.
"""

from __future__ import annotations

import argparse
from collections import Counter
import copy
import difflib
import json
import math
import os
import sys
import tempfile
from typing import Any


SCHEDULING = ("dependsOn", "parallelAllowed", "plannedFiles", "areas")
EVIDENCE = ("commits", "tests", "specs", "reviews")


def unique_object(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f"Duplicate JSON field {name!r}.")
        result[name] = value
    return result


def identifier(row, key, location, protect):
    if not isinstance(row, dict) or key not in row:
        raise ValueError(f"{location} requires a field named {key!r}.")
    value = row[key]
    if isinstance(value, str) and value.strip():
        return value
    if not protect and (type(value) is int or (type(value) is float and math.isfinite(value))):
        return str(value)
    raise ValueError(f"Invalid {key!r} in {location}.")


def required_fields(target):
    columns = target.get("columns", [])
    if not isinstance(columns, list):
        raise ValueError("TARGET columns must be an array.")
    names = set()
    for column in columns:
        if not isinstance(column, dict) or not isinstance(column.get("name"), str):
            raise ValueError("Invalid column descriptor in TARGET.")
        if column.get("required") is True:
            names.add(column["name"])
    return names


def check_register_row(old, new, required):
    row_id = new["id"]
    missing = (set(old) | required) - set(new)
    if missing:
        raise ValueError(f"{row_id}: missing fields: {', '.join(sorted(missing))}.")
    if "evidence" not in new:
        return
    prior = old.get("evidence", {})
    current = new["evidence"]
    if not isinstance(prior, dict) or not isinstance(current, dict):
        raise ValueError(f"{row_id}: evidence must be an object.")
    for field in sorted(set(EVIDENCE) | set(prior) | set(current)):
        before, after = prior.get(field, []), current.get(field)
        if not isinstance(before, list) or not isinstance(after, list):
            raise ValueError(f"{row_id}: evidence.{field} must be an array.")
        # Compare structured entries by content. Preserve repeated entries too.
        def entries(items):
            return Counter(json.dumps(x, sort_keys=True) for x in items)
        if entries(before) - entries(after):
            raise ValueError(f"{row_id}: update removes entries from evidence.{field}.")


def records_of(value: Any, path: str) -> list[Any]:
    for name in [p for p in path.split(".") if p]:
        if not isinstance(value, dict) or name not in value:
            raise ValueError(f"Cannot find the list at {path!r}.")
        value = value[name]
    if not isinstance(value, list):
        raise ValueError(f"Expected an array at {path or '<root>'}.")
    return value


def merge(target: Any, source: Any, path: str, key: str, keep: list[str], *, protect: bool = False) -> tuple[Any, dict[str, int]]:
    if protect and (path != "table" or key != "id"):
        raise ValueError("Register protection requires table and id.")
    merged = copy.deepcopy(target)
    rows = records_of(merged, path)
    required = required_fields(target) if protect else set()
    if protect:
        keep = [*keep, *SCHEDULING]
    if protect and isinstance(source, dict) and "table" in source:
        if key in source:
            raise ValueError("SOURCE contains both table and id. Supply the intended rows as a list.")
        incoming = records_of(source, path)
    elif isinstance(source, dict) and key in source:
        incoming = [source]
    elif isinstance(source, list):
        incoming = source
    else:
        incoming = records_of(source, path)
    index: dict[str, int] = {}
    for position, row in enumerate(rows):
        record_id = identifier(row, key, f"TARGET row {position}", protect)
        if record_id in index:
            raise ValueError(f"Duplicate {key} in TARGET: {record_id!r}.")
        index[record_id] = position
    counts = {"updated": 0, "added": 0, "unchanged": 0}
    seen: set[str] = set()
    for position, row in enumerate(incoming):
        record_id = identifier(row, key, f"SOURCE row {position}", protect)
        if record_id in seen:
            raise ValueError(f"Duplicate {key} in SOURCE: {record_id!r}.")
        seen.add(record_id)
        if record_id in index:
            old = rows[index[record_id]]
            new = dict(row)
            for field in keep:
                if field in old:
                    new[field] = old[field]
                else:
                    new.pop(field, None)
            if protect:
                check_register_row(old, new, required)
            same = serialize(new, 0) == serialize(old, 0)
            counts["unchanged" if same else "updated"] += 1
            rows[index[record_id]] = new
        else:
            if protect:
                check_register_row({}, row, required)
            rows.append(row)
            counts["added"] += 1
    return merged, counts


def affected_ids(target, merged):
    """List changed rows and downstream dependents in table order."""
    from graphlib import CycleError, TopologicalSorter

    def content(row):
        return json.dumps(row, sort_keys=True, allow_nan=False)

    old = {row["id"]: row for row in target["table"]}
    dependents = {row["id"]: [] for row in merged["table"]}
    changed = set()
    graph = TopologicalSorter()
    for row in merged["table"]:
        key = row["id"]
        deps = row.get("dependsOn")
        if not isinstance(deps, list):
            raise ValueError(f"{key}: expected an array in dependsOn.")
        for dep in deps:
            if not isinstance(dep, str) or dep not in dependents:
                raise ValueError(f"{key}: invalid dependsOn reference {dep!r}.")
            dependents[dep].append(key)
        graph.add(key, *deps)
        if key not in old or content(old[key]) != content(row):
            changed.add(key)
    try:
        graph.prepare()
    except CycleError as exc:
        raise ValueError(f"Dependency cycle: {exc.args[1]}") from exc

    pending = list(changed)
    while pending:
        for key in dependents[pending.pop()]:
            if key not in changed:
                changed.add(key)
                pending.append(key)
    return [key for key in dependents if key in changed]


def serialize(value: Any, indent: int) -> str:
    return json.dumps(value, ensure_ascii=False, indent=indent, allow_nan=False) + "\n"


def reject_constant(token: str):
    raise ValueError(f"Invalid JSON number: {token}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", metavar="TARGET", help="Read the destination list from this file.")
    parser.add_argument("source", metavar="SOURCE", help="Read the incoming records from this file.")
    parser.add_argument("--list", default="table", help="Use a dot-separated list path (default: table). Use an empty path for a root array.")
    parser.add_argument("--key", default="id", help="Match records by this field (default: id).")
    parser.add_argument("--keep", default="", help="Preserve these TARGET fields on matched rows. Separate names with commas.")
    parser.add_argument("--indent", type=int, default=2, help="Use this many spaces per level (default: 2).")
    parser.add_argument("--write", action="store_true", help="Write changes to TARGET. The default is a preview.")
    parser.add_argument("--protect-register", action="store_true",
                        help="Protect scheduling fields, row fields and evidence in table.")
    parser.add_argument("--show-affected", action="store_true",
                        help="List changed and dependent IDs only. Requires --protect-register.")
    args = parser.parse_args(argv)
    if args.show_affected and (args.write or not args.protect_register):
        parser.error("--show-affected requires --protect-register and cannot use --write.")
    if args.protect_register and (args.list != "table" or args.key != "id"):
        parser.error("--protect-register requires --list table and --key id")
    keep = [field.strip() for field in args.keep.split(",") if field.strip()]
    try:
        with open(args.target, encoding="utf-8") as handle:
            original_text = handle.read()
        target = json.loads(original_text, object_pairs_hook=unique_object, parse_constant=reject_constant)
        with open(args.source, encoding="utf-8") as handle:
            source = json.load(handle, object_pairs_hook=unique_object, parse_constant=reject_constant)
        if args.protect_register and isinstance(source, dict) and "table" in source and source.get("notes"):
            print("json_merge_by_id: warning: SOURCE notes are not merged. Reconcile them separately.",
                  file=sys.stderr)
        merged, counts = merge(target, source, args.list, args.key, keep, protect=args.protect_register)
        if args.show_affected:
            print(json.dumps(affected_ids(target, merged)))
            return 0
        before, after = serialize(target, args.indent), serialize(merged, args.indent)
        after.encode("utf-8")
    except (OSError, ValueError) as exc:
        print(f"json_merge_by_id: {exc}", file=sys.stderr)
        return 1
    if before != original_text:
        print("json_merge_by_id: warning: writing would also reformat TARGET", file=sys.stderr)
    for line in difflib.unified_diff(before.splitlines(), after.splitlines(), args.target, args.target,
                                     n=0, lineterm=""):
        print(line)
    if args.write and after != before:
        directory = os.path.dirname(os.path.abspath(args.target))
        temp = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=directory,
                                             prefix=".json_merge_", delete=False) as handle:
                temp = handle.name
                handle.write(after)
            os.chmod(temp, os.stat(args.target).st_mode & 0o7777)
            os.replace(temp, args.target)
            temp = None
        except OSError as exc:
            print(f"json_merge_by_id: Cannot update TARGET. {exc}", file=sys.stderr)
            return 1
        finally:
            if temp is not None:
                try:
                    os.unlink(temp)
                except FileNotFoundError:
                    pass
                except OSError as exc:
                    print(f"json_merge_by_id: Cannot remove temporary file. {exc}", file=sys.stderr)
    print(f"merged by {args.key}: {counts['updated']} updated, {counts['added']} added, "
          f"{counts['unchanged']} unchanged{'' if args.write else ' (dry run)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
