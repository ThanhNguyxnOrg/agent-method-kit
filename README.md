![Agent Method Kit theme](assets/theme.jpg)

# Agent Method Kit

**Research-backed methods, portable Agent Skills, and executable quality tools.**

Agent Method Kit (AMK) is an open-source suite for improving how AI agents frame problems, make decisions, plan work, manage risk, verify claims, evaluate outputs, refine results, and communicate.

It is designed for **skills-compatible agent runtimes**, not for one model, vendor, editor, or orchestration framework.

[![CI](https://github.com/ThanhNguyxnOrg/agent-method-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/ThanhNguyxnOrg/agent-method-kit/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-blue)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Why this project exists

A method name or a clever prompt is not a capability guarantee. AMK turns useful methods into focused, inspectable skill packages with explicit activation conditions, procedures, limitations, deterministic helpers, and evaluation cases.

The design is informed by:
- **Agent Skills**: open directory format, progressive disclosure, references, scripts, and assets.
- **Superpowers**: composable workflows, explicit gates, process discipline, and testing skills under realistic pressure. AMK does not copy Superpowers' skill text or claim to replace its software-development methodology.
- **SkillsBench (2026)**: evidence that curated skills can help, but effects vary; focused skills can outperform comprehensive manuals and skills can make some tasks worse. Every AMK skill therefore states when *not* to use it and is evaluated independently.
- **LLM research**: ReAct, Tree of Thoughts, Plan-and-Solve, Self-Refine, Reflexion, CRITIC, RARR, FActScore, SelfCheckGPT, AgentBench, and related work. See [research/BIBLIOGRAPHY.md](research/BIBLIOGRAPHY.md).

## Included skills

| Skill | Purpose | Main executable support |
|---|---|---|
| [method-router](skills/method-router/SKILL.md) | Select the smallest useful set of methods | Routing reference |
| [problem-framing](skills/problem-framing/SKILL.md) | Scope, decompose, and structure problems | Decomposition validator |
| [decision-loop](skills/decision-loop/SKILL.md) | Observe, orient, decide, act, and learn | Decision-record template |
| [execution-planning](skills/execution-planning/SKILL.md) | Convert goals into dependency-aware plans | DAG/plan validator |
| [premortem-risk](skills/premortem-risk/SKILL.md) | Anticipate failure and prioritize mitigations | Risk scoring helper |
| [evidence-verification](skills/evidence-verification/SKILL.md) | Track and verify atomic claims | Claim-ledger validator |
| [quality-rubric](skills/quality-rubric/SKILL.md) | Evaluate outputs against explicit criteria | Weighted rubric scorer |
| [iterative-refinement](skills/iterative-refinement/SKILL.md) | Improve outputs using actionable feedback | Evaluation loop guidance |
| [clear-communication](skills/clear-communication/SKILL.md) | Produce direct, audience-aware communication | Output templates |

Each skill is independently installable: copy its directory into a compatible runtime's skills location. The root [skills/](skills/) directory is the source catalog.

## Quick start

Install all nine skills into a project with npm:

```bash
# Claude Code (.claude/skills/)
npx @thanhnguyxn/agent-method-kit

# Codex (.agents/skills/)
npx @thanhnguyxn/agent-method-kit codex
```

Or work from a clone:

1. Browse [the skill catalog](skills/README.md).
2. Install one or more skill folders into a skills-compatible agent runtime. Installation paths differ by runtime; consult that runtime's documentation.
3. Tell the agent the task normally. Skills should be discovered through their descriptions and activated only when relevant.
4. When a skill includes scripts, run them with Python 3.10+ using the command shown in that skill.

To validate this repository locally:

```bash
python tools/validate_suite.py
python -m unittest discover -s tests -v
```

Optional reference validation with the official tool:

```bash
skills-ref validate skills/*
```

AMK's own validator intentionally uses only the Python standard library. The official `skills-ref` tool remains the authority for complete specification conformance.

## Design principles

1. **Portable first.** Skills use the open Agent Skills format and avoid mandatory vendor-specific tool names.
2. **Small, composable units.** Load only the methods relevant to the task.
3. **Evidence over confidence.** Distinguish observed facts, assumptions, inferences, and unknowns.
4. **Tools for determinism.** Use scripts for validation, graph checks, arithmetic, schema checks, and repeatable evaluation—not for pretending judgment is deterministic.
5. **External feedback for correction.** A model's unsupported self-critique is not proof of correctness.
6. **Explicit boundaries.** Do not take irreversible or externally consequential actions without the required authorization.
7. **Measure negative effects.** Compare skill-assisted runs with a no-skill baseline, including regressions and cost.
8. **Research transparency.** Label empirical findings, practitioner frameworks, and project design choices separately.

## What AMK does not do

- It does not change a model's weights, context window, or reasoning budget.
- It does not create browser, filesystem, shell, or API permissions.
- It does not guarantee factuality or successful task completion.
- It does not treat OODA, BLUF, MECE, SCARF, or pre-mortem as experimentally proven LLM prompt commands.
- It does not require all skills to run for every task.

## Repository map

- `skills/`: independently installable skills and their local resources.
- `research/`: cited literature and evidence-to-design mapping.
- `docs/`: architecture, compatibility, safety, and evaluation guidance.
- `tools/`: repository-wide validation and benchmark utilities.
- `tests/`: deterministic tests for the tools and schemas.

## Status

AMK is an initial research-backed implementation. The skills and deterministic helpers are implemented and testable; **cross-model behavioral gains have not yet been established by this repository**. See [docs/evaluation.md](docs/evaluation.md) for the evaluation protocol and the evidence required before making performance claims.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions should add a concrete failure or use case, a focused skill change, tests, and source attribution where applicable.
