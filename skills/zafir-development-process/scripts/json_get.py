#!/usr/bin/env python3
"""Read a JSON value from a UTF-8 file. Use an ID to select a register row.

Omit PATH or pass an empty path to print the whole document.
Separate path segments with dots. Use a field name, an array index or
name[ID]. Index 0 selects the first item. Index -1 selects the last item.
An ID must match exactly one record. Ignore absent or null keys. Quote paths that contain brackets.

Examples:
    python3 json_get.py docs/specs/STATUS.json 'table[invoicing-03]'
    python3 json_get.py docs/specs/STATUS.json 'table[invoicing-03].implementation.state'
    python3 json_get.py docs/specs/STATUS.json 'notes.-1'
    python3 json_get.py matrix.json 'rows[DP71-22-3]' --key requirement --fields status,notes

Exit codes:
    0  The command printed a JSON value.
    1  The file or selection could not be read, or multiple records matched.
    2  The arguments are invalid.

This script uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Any

SEGMENT = re.compile(r"^(?P<name>[^\[\]]*)(?:\[(?P<id>[^\]]+)\])?$")


class NotFound(Exception):
    pass


def select(value: Any, path: str, key: str) -> Any:
    for raw in [p for p in path.split(".") if p] if path else []:
        match = SEGMENT.match(raw)
        if not match:
            raise NotFound(f"Invalid path segment {raw!r}.")
        name, record_id = match["name"], match["id"]
        if name:
            value = step(value, name)
        if record_id is not None:
            if not isinstance(value, list):
                raise NotFound(f"Expected an array at {raw!r}.")
            found = [
                item for item in value
                if isinstance(item, dict)
                and item.get(key) is not None
                and str(item[key]) == record_id
            ]
            if len(found) != 1:
                raise NotFound(f"Expected one record with {key}={record_id!r}. Found {len(found)}.")
            value = found[0]
    return value


def step(value: Any, name: str) -> Any:
    if isinstance(value, dict):
        if name not in value:
            raise NotFound(f"The object has no field named {name!r}.")
        return value[name]
    if isinstance(value, list) and re.fullmatch(r"-?\d+", name):
        try:
            return value[int(name)]
        except IndexError as exc:
            raise NotFound(f"Index {name} is outside the array.") from exc
    raise NotFound(f"Cannot select {name!r} from a value of type {type(value).__name__}.")


def reject_constant(token: str):
    raise ValueError(f"Invalid JSON number: {token}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", metavar="FILE", help="Read this UTF-8 JSON file.")
    parser.add_argument("path", metavar="PATH", nargs="?", default="", help="Select a value by path.")
    parser.add_argument("--key", default="id", help="Match ID against this field (default: id).")
    parser.add_argument("--fields", help="Keep the listed object fields. Use commas without spaces. By default, omit missing fields.")
    parser.add_argument("--compact", action="store_true", help="Print the result on one line.")
    parser.add_argument("--strict-fields", action="store_true",
                        help="Fail if any field listed in --fields is missing.")
    args = parser.parse_args(argv)
    if args.strict_fields and not args.fields:
        parser.error("--strict-fields requires --fields")
    try:
        with open(args.file, encoding="utf-8") as handle:
            data = json.load(handle, parse_constant=reject_constant)
    except OSError as exc:
        print(f"json_get: Cannot read {args.file!r}. {exc.strerror}", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"json_get: {args.file!r} is not valid UTF-8.", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"json_get: Invalid JSON in {args.file!r} at line {exc.lineno}, column {exc.colno}.",
              file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"json_get: {args.file!r}: {exc}", file=sys.stderr)
        return 1
    try:
        value = select(data, args.path, args.key)
    except NotFound as exc:
        print(f"json_get: {exc}", file=sys.stderr)
        return 1
    if args.fields:
        if not isinstance(value, dict):
            print("json_get: The --fields option requires a JSON object.", file=sys.stderr)
            return 2
        fields = args.fields.split(",")
        if args.strict_fields:
            missing = [field for field in fields if field not in value]
            if missing:
                print(f"json_get: Missing fields: {', '.join(missing)}.", file=sys.stderr)
                return 1
        value = {field: value[field] for field in fields if field in value}
    print(json.dumps(value, ensure_ascii=False, indent=None if args.compact else 2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
