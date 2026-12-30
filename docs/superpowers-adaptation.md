# Learning from Superpowers without copying it

AMK studies the public design of [obra/superpowers](https://github.com/obra/superpowers) as a mature example of composable agent skills and a software-development methodology. The latest release verified for this initial design is v7.1.0 (12 December 2026).

## Practices worth learning from

- **Composable workflows:** skills have distinct responsibilities and can call attention to related skills when needed.
- **Activation discipline:** descriptions should match observable triggers; do not load every method for every task.
- **Progressive disclosure:** keep core instructions focused and move detailed material to references.
- **Explicit gates:** define approval, verification, and completion conditions rather than relying on confident narration.
- **Skill testing:** treat behavior instructions as testable artifacts. Run a no-skill baseline and compare outcomes with the skill present.
- **Cross-harness adaptation:** keep portable behavior separate from runtime-specific tools and invocation details.
- **Operational maturity:** scripts, fixtures, test logs, safety checks, and release notes are part of the product.

## AMK differences

Superpowers is a software-development methodology with workflows such as brainstorming, TDD, debugging, planning, and branch completion. AMK is broader and focuses on general-purpose methods: problem framing, decision loops, planning, risk, evidence, evaluation, refinement, and communication.

AMK does not copy Superpowers' SKILL.md text, prompts, helper scripts, process templates, or implementation. It independently applies general lessons from the public project and cites the project as design inspiration.

## Adaptation principles

1. Preserve the method's purpose, not its slogan.
2. Define when it applies and when it does not.
3. Keep skill instructions focused and portable.
4. Use scripts for deterministic checks, not as a substitute for judgment.
5. Verify that a skill improves the target behavior; remove or revise it when it introduces regressions.
