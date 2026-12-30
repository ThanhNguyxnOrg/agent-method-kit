#!/usr/bin/env python3
"""Check a structured problem map for missing framing fields and duplicate categories."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]
    for field in ("outcome", "scope", "coverage_statement", "out_of_scope"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            errors.append(f"{field} must be a non-empty string")
    categories = data.get("categories")
    if not isinstance(categories, list) or not categories:
        return errors + ["categories must be a non-empty array"]
    seen: set[str] = set()
    for index, item in enumerate(categories):
        prefix = f"categories[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        for field in ("id", "label", "scope", "overlap_check"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{prefix}.{field} must be a non-empty string")
        ident = item.get("id")
        if isinstance(ident, str):
            if ident in seen:
                errors.append(f"duplicate category id: {ident}")
            seen.add(ident)
        if item.get("overlap_check", "").lower() not in {"checked: none identified", "checked: overlap documented"}:
            errors.append(f"{prefix}.overlap_check must record a checked result")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        errors = validate(data)
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
        return 2
    print(json.dumps({"status": "failed" if errors else "passed", "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
