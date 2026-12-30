#!/usr/bin/env python3
"""Score an evidence-backed weighted rubric and enforce mandatory gates."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def evaluate(data: Any) -> dict[str, Any]:
    errors: list[str] = []
    if not isinstance(data, dict) or not isinstance(data.get("criteria"), list) or not data["criteria"]:
        return {"status": "failed", "errors": ["root must contain a non-empty criteria array"]}
    threshold = data.get("threshold", 75)
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not 0 <= threshold <= 100:
        errors.append("threshold must be a number from 0 to 100")
        threshold = 75
    seen: set[str] = set()
    weighted = 0.0
    total_weight = 0.0
    gates: list[str] = []
    details: list[dict[str, Any]] = []
    for index, item in enumerate(data["criteria"]):
        prefix = f"criteria[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        ident = item.get("id")
        if not isinstance(ident, str) or not ident.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
            continue
        if ident in seen:
            errors.append(f"duplicate criterion id: {ident}")
        seen.add(ident)
        weight, score = item.get("weight"), item.get("score")
        if isinstance(weight, bool) or not isinstance(weight, (int, float)) or weight <= 0:
            errors.append(f"{prefix}.weight must be a positive number")
            continue
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not 0 <= score <= 4:
            errors.append(f"{prefix}.score must be a number from 0 to 4")
            continue
        evidence = item.get("evidence", "")
        required = item.get("required", False)
        minimum = item.get("minimum_score", 0)
        if not isinstance(required, bool):
            errors.append(f"{prefix}.required must be boolean")
            required = False
        if isinstance(minimum, bool) or not isinstance(minimum, (int, float)) or not 0 <= minimum <= 4:
            errors.append(f"{prefix}.minimum_score must be from 0 to 4")
            minimum = 0
        missing_evidence = not isinstance(evidence, str) or not evidence.strip()
        gate_failed = required and (missing_evidence or score < minimum)
        if gate_failed:
            gates.append(ident)
        weighted += float(weight) * float(score) / 4
        total_weight += float(weight)
        details.append({"id": ident, "score": score, "weight": weight, "required": required,
                        "gate_failed": gate_failed, "evidence_present": not missing_evidence})
    if errors:
        return {"status": "failed", "errors": errors}
    if total_weight <= 0:
        return {"status": "failed", "errors": ["total weight must be positive"]}
    total = weighted / total_weight * 100
    passed = total >= threshold and not gates
    return {
        "schema_version": 1,
        "status": "passed" if passed else "failed",
        "total_score": round(total, 2),
        "threshold": threshold,
        "failed_gates": gates,
        "criteria": details,
        "recommendation": "accept" if passed else "revise",
        "note": "Weighted score is arithmetic over supplied judgments; it does not establish that scores or evidence are valid."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        result = evaluate(data)
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result.get("status") == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
