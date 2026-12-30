# Contributing

Thanks for helping improve Agent Method Kit (AMK).

## Contribution standard

A good contribution is focused, reusable, testable, and honest about its evidence. Do not add a method merely because it has a memorable acronym.

For a new or materially changed skill:

1. Identify a recurring task and a concrete failure mode.
2. State when the skill should and should not activate.
3. Distinguish empirical research from practitioner frameworks and design judgments.
4. Prefer a focused skill over a broad manual.
5. Add one strong worked example and relevant references.
6. Add deterministic scripts only where exact validation or computation is possible.
7. Add positive, negative, and boundary evaluation cases.
8. Run the repository validator and test suite.

## Skill format

Every skill lives in `skills/<skill-name>/SKILL.md` and follows the [Agent Skills specification](https://agentskills.io/specification). Required frontmatter:

```yaml
---
name: skill-name
description: Describes what the skill does and when to use it.
---
```

Keep skill instructions focused. Move large references and reusable tools into sibling directories. Use relative paths. Avoid harness-specific commands in the portable core.

## Research and attribution

- Cite primary papers, official specifications, or original framework sources.
- Record title, authors, year, venue, DOI/arXiv/official URL, findings, limitations, and AMK design implication in `research/BIBLIOGRAPHY.md`.
- Do not claim a paper proves more than its tested tasks and models support.
- Mark unreviewed ideas as proposals.
- Do not copy substantial prose, prompts, scripts, diagrams, or skill text from other projects. Learn from their public design principles and write original implementations.

## Tests

Run:

```bash
python tools/validate_suite.py
python -m unittest discover -s tests -v
```

If you change a script, add tests for valid input, invalid input, and at least one edge case. If you change behavior-shaping instructions, add or update evaluation scenarios.

## Pull requests

Include:
- problem and intended user
- changed skill(s) and activation boundaries
- evidence and sources
- script/API changes
- tests and actual output
- compatibility notes
- known limitations and possible regressions

Do not report tests as passing unless they were run on the submitted revision.
