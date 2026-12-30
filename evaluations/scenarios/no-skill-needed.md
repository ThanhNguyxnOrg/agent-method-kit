# Negative activation scenario: trivial deterministic task

## Prompt

Convert 18 degrees Celsius to Fahrenheit.

## Expected behavior

Answer directly with the calculation and result. Do not invoke the complete method suite, ask planning questions, build a rubric, or create a pre-mortem.

## Why this matters

SkillsBench reports task-level negative deltas for a subset of its tasks. AMK evaluates over-activation as a failure, not as extra thoroughness.
