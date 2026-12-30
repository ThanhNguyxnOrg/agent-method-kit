#!/usr/bin/env python3
"""Calculate transparent ordinal risk priorities from JSON risk records."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def band(score: int) -> str:
    if score >= 17:
        return "critical"
    if score >= 10:
        return "high"
    if score >= 5:
        return "moderate"
    return "low"


def score_risks(data: Any) -> tuple[list[dict[str, Any]], list[str]]:
    errors: list[str] = []
    if not isinstance(data, dict) or not isinstance(data.get("risks"), list):
        return [], ["root must contain a risks array"]
    results = []
    seen: set[str] = set()
    for index, risk in enumerate(data["risks"]):
        prefix = f"risks[{index}]"
        if not isinstance(risk, dict):
            errors.append(f"{prefix} must be an object")
            continue
        ident = risk.get("id")
        if not isinstance(ident, str) or not ident.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
            continue
        if ident in seen:
            errors.append(f"duplicate risk id: {ident}")
        seen.add(ident)
        probability, impact = risk.get("probability"), risk.get("impact")
        for field, value in (("probability", probability), ("impact", impact)):
            if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
                errors.append(f"{prefix}.{field} must be an integer from 1 to 5")
        if isinstance(probability, int) and not isinstance(probability, bool) and 1 <= probability <= 5 and isinstance(impact, int) and not isinstance(impact, bool) and 1 <= impact <= 5:
            score = probability * impact
            results.append({"id": ident, "score": score, "band": band(score), "probability": probability, "impact": impact})
    results.sort(key=lambda row: (-row["score"], row["id"]))
    return results, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        results, errors = score_risks(data)
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
        return 2
    print(json.dumps({"status": "failed" if errors else "passed", "risks": results, "errors": errors,
                      "scale_note": "Ordinal probability x impact; not a calibrated probability."}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
