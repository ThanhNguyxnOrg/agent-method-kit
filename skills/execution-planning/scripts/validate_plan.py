#!/usr/bin/env python3
"""Validate task IDs, dependencies, and cycles in a JSON execution plan."""
from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path
from typing import Any


def validate(data: Any) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    order: list[str] = []
    if not isinstance(data, dict):
        return ["root must be an object"], order
    if not isinstance(data.get("goal"), str) or not data["goal"].strip():
        errors.append("goal must be a non-empty string")
    tasks = data.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        return errors + ["tasks must be a non-empty array"], order
    by_id: dict[str, dict[str, Any]] = {}
    for index, task in enumerate(tasks):
        if not isinstance(task, dict):
            errors.append(f"tasks[{index}] must be an object")
            continue
        task_id = task.get("id")
        if not isinstance(task_id, str) or not task_id.strip():
            errors.append(f"tasks[{index}].id must be a non-empty string")
            continue
        if task_id in by_id:
            errors.append(f"duplicate task id: {task_id}")
        by_id[task_id] = task
        for field in ("title", "deliverable", "verification"):
            if not isinstance(task.get(field), str) or not task[field].strip():
                errors.append(f"task {task_id}: {field} must be a non-empty string")
        if not isinstance(task.get("depends_on", []), list):
            errors.append(f"task {task_id}: depends_on must be an array")
    indegree = {task_id: 0 for task_id in by_id}
    outgoing = {task_id: [] for task_id in by_id}
    for task_id, task in by_id.items():
        deps = task.get("depends_on", [])
        if not isinstance(deps, list):
            continue
        for dep in deps:
            if dep not in by_id:
                errors.append(f"task {task_id}: unknown dependency {dep!r}")
            elif dep == task_id:
                errors.append(f"task {task_id}: cannot depend on itself")
            else:
                indegree[task_id] += 1
                outgoing[dep].append(task_id)
    queue = deque(sorted(task_id for task_id, count in indegree.items() if count == 0))
    while queue:
        current = queue.popleft()
        order.append(current)
        for nxt in outgoing[current]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    if len(order) != len(by_id):
        errors.append("dependency cycle detected")
    return errors, order


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        errors, order = validate(data)
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
        return 2
    print(json.dumps({"status": "failed" if errors else "passed", "errors": errors, "execution_order": order}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
