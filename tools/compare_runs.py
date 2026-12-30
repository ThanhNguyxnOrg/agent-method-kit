#!/usr/bin/env python3
"""Compare task-level baseline and treatment outcomes from an AMK evaluation run."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or not isinstance(value.get("tasks"), list):
        raise ValueError(f"{path}: expected an object with a tasks array")
    return value


def indexed(run: dict[str, Any], label: str) -> dict[str, bool]:
    out: dict[str, bool] = {}
    for row in run["tasks"]:
        if not isinstance(row, dict) or not isinstance(row.get("task_id"), str):
            raise ValueError(f"{label}: each task needs a string task_id")
        if not isinstance(row.get("success"), bool):
            raise ValueError(f"{label}: task {row.get('task_id')} needs boolean success")
        if row["task_id"] in out:
            raise ValueError(f"{label}: duplicate task_id {row['task_id']}")
        out[row["task_id"]] = row["success"]
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("treatment", type=Path)
    args = parser.parse_args()
    try:
        base = indexed(load(args.baseline), "baseline")
        treat = indexed(load(args.treatment), "treatment")
        if set(base) != set(treat):
            raise ValueError("baseline and treatment must contain exactly the same task IDs")
        n = len(base)
        if not n:
            raise ValueError("no tasks to compare")
        b = sum(base.values())
        t = sum(treat.values())
        wins = sum(not base[k] and treat[k] for k in base)
        regressions = sum(base[k] and not treat[k] for k in base)
        result = {
            "schema_version": 1,
            "tasks": n,
            "baseline_successes": b,
            "treatment_successes": t,
            "baseline_rate": b / n,
            "treatment_rate": t / n,
            "delta_percentage_points": (t - b) * 100 / n,
            "improved_tasks": wins,
            "regressed_tasks": regressions,
            "unchanged_tasks": n - wins - regressions,
            "warning": "Descriptive comparison only; use adequate sample sizes and uncertainty estimates before claiming a general effect.",
        }
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
