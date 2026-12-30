#!/usr/bin/env python3
"""Validate AMK skill folders and local references using only the Python standard library."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REF_RE = re.compile(r"(?<![\w])((?:scripts|references|assets|schemas)/[A-Za-z0-9_./-]+)")


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter opening delimiter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("missing YAML frontmatter closing delimiter")
    metadata: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip("\"'")
    return metadata, text[end + 5:]


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir}: missing SKILL.md"]
    try:
        meta, body = frontmatter(skill_file)
    except (OSError, ValueError) as exc:
        return [f"{skill_file}: {exc}"]
    name = meta.get("name", "")
    description = meta.get("description", "")
    if not NAME_RE.fullmatch(name):
        errors.append(f"{skill_file}: invalid name {name!r}")
    if name != skill_dir.name:
        errors.append(f"{skill_file}: name {name!r} must match directory {skill_dir.name!r}")
    if not description:
        errors.append(f"{skill_file}: description is required")
    if len(description) > 1024:
        errors.append(f"{skill_file}: description exceeds 1024 characters")
    if len(body.splitlines()) > 500:
        errors.append(f"{skill_file}: body exceeds recommended 500-line limit")
    for ref in REF_RE.findall(body):
        target = (skill_dir / ref).resolve()
        if not target.is_relative_to(skill_dir.resolve()):
            errors.append(f"{skill_file}: reference escapes skill directory: {ref}")
        elif not target.exists():
            errors.append(f"{skill_file}: dangling local reference: {ref}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    skills_root = ROOT / "skills"
    errors: list[str] = []
    dirs = sorted(p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not dirs:
        errors.append("skills/: no skill directories found")
    for skill_dir in dirs:
        errors.extend(validate_skill(skill_dir))
    result = {"status": "failed" if errors else "passed", "skills_checked": len(dirs), "errors": errors}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['status'].upper()}: checked {len(dirs)} skills")
        for error in errors:
            print(f"- {error}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
