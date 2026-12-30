# Compatibility

## Target

AMK targets products that implement the open Agent Skills directory format or can load a skill folder with equivalent semantics.

Potential targets include Claude Code, OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI, OpenCode, and other skills-compatible agents. Listing a product as a target is not a claim that every optional field, script, or install path works identically there.

## Portable contract

A compatible loader should:
1. Discover a folder with a `SKILL.md`.
2. Parse required YAML frontmatter fields `name` and `description`.
3. Expose the description for skill discovery.
4. Load the skill body when activated.
5. Allow relative references to supporting files.
6. Where supported, allow scripts to be run with an explicitly available interpreter.

AMK sticks to required frontmatter fields in its portable skills. It does not depend on experimental `allowed-tools` behavior.

## Script requirements

- Python 3.10+ for bundled Python helpers.
- Python standard library only.
- Invoke scripts through the interpreter, for example `python scripts/validate_plan.py --input plan.json`.
- Scripts accept UTF-8 JSON files and write JSON to stdout or an explicitly requested output file.
- Paths are relative to the skill directory when the skill is installed independently.

## Runtime-specific behavior

Capabilities such as subagents, browser access, search, code execution, effort controls, persistent memory, approval prompts, and native TODO tools differ by harness. A skill must check whether a capability exists and provide a manual fallback when practical.

## Verified compatibility matrix

The matrix below tracks testing performed by AMK maintainers, not marketing claims.

| Runtime | Skills discovery | Script execution | Status |
|---|---|---|---|
| Agent Skills reference format | Yes | Python interpreter dependent | Format target |
| Claude Code | Not yet tested in this repository | Not yet tested | Planned validation |
| Codex | Not yet tested in this repository | Not yet tested | Planned validation |
| GitHub Copilot | Not yet tested in this repository | Not yet tested | Planned validation |
| Cursor | Not yet tested in this repository | Not yet tested | Planned validation |
| Gemini CLI | Not yet tested in this repository | Not yet tested | Planned validation |
| OpenCode | Not yet tested in this repository | Not yet tested | Planned validation |

Update this table only after following the documented manual compatibility test.
