#!/usr/bin/env python3
"""Validate structure and minimum provenance fields in an atomic claim ledger."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

STATUSES = {"supported", "contradicted", "unverified"}


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict) or not isinstance(data.get("claims"), list):
        return ["root must contain a claims array"]
    seen: set[str] = set()
    for index, claim in enumerate(data["claims"]):
        prefix = f"claims[{index}]"
        if not isinstance(claim, dict):
            errors.append(f"{prefix} must be an object")
            continue
        ident, text, status = claim.get("id"), claim.get("text"), claim.get("status")
        if not isinstance(ident, str) or not ident.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
        elif ident in seen:
            errors.append(f"duplicate claim id: {ident}")
        else:
            seen.add(ident)
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{prefix}.text must be a non-empty string")
        if status not in STATUSES:
            errors.append(f"{prefix}.status must be one of {sorted(STATUSES)}")
        sources = claim.get("sources", [])
        if not isinstance(sources, list):
            errors.append(f"{prefix}.sources must be an array")
            continue
        if status in {"supported", "contradicted"} and not sources:
            errors.append(f"{prefix}: {status} requires at least one source")
        for sindex, source in enumerate(sources):
            sp = f"{prefix}.sources[{sindex}]"
            if not isinstance(source, dict):
                errors.append(f"{sp} must be an object")
                continue
            for field in ("title", "url", "accessed_at", "excerpt"):
                if not isinstance(source.get(field), str) or not source[field].strip():
                    errors.append(f"{sp}.{field} must be a non-empty string")
            url = source.get("url", "")
            if isinstance(url, str) and url:
                parsed = urlparse(url)
                if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                    errors.append(f"{sp}.url must be an absolute http(s) URL")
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
    print(json.dumps({"status": "failed" if errors else "passed", "claims_checked": len(data.get("claims", [])) if isinstance(data, dict) else 0,
                      "errors": errors, "note": "Structural validation only; source support requires semantic review."}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
