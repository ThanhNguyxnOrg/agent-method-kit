# Evaluation protocol

## Why evaluation is mandatory

SkillsBench (2026) finds that curated skills can improve performance on average while still producing negative deltas on a subset of tasks. AMK therefore treats the effect of each skill as an empirical question.

## Experimental arms

For each task and runtime/model configuration, compare:

1. **Baseline:** no AMK skill.
2. **Single-skill:** only the relevant AMK skill.
3. **Suite/routed:** method-router plus skills the router selects.
4. **Optional ablation:** remove one skill from the routed configuration.

Keep the prompt, tools, model version, temperature/effort settings, context, task data, and evaluator constant wherever possible. Record deviations.

## Task set design

Every task record should include:
- stable task ID and domain
- user request and fixture/data
- expected properties or deterministic verifier
- severity-weighted failure conditions
- whether external tools are available
- whether the task is in or out of scope for a skill

Include positive activation, negative activation, boundary, adversarial, and pressure scenarios. Avoid evaluating a skill only on examples that mirror its own instructions.

## Metrics

- task success rate
- constraint satisfaction
- factual claim support / evidence coverage
- plan validity and dependency correctness
- risk recall and false-positive rate
- rubric agreement against independent human ratings
- regression rate
- token use and latency
- tool calls and external cost

For a binary task outcome, report numerator, denominator, and confidence intervals. For paired tasks, report per-task deltas. Do not infer significance from a handful of examples.

## Deterministic vs semantic evaluation

Use deterministic checks for exact properties: JSON validity, required fields, graph acyclicity, arithmetic, file existence, and test exit codes.

Use blind human review or calibrated independent evaluation for semantic quality. LLM-as-a-judge is not ground truth; use multiple judges or human adjudication for high-impact conclusions and measure agreement.

## Reporting

Each report must include:
- commit and skill versions
- model, runtime, tools, settings, and date
- task set version and sample size
- baseline and treatment results
- task-level negative deltas
- cost/latency
- evaluator protocol and disagreement
- limitations and reproducibility instructions

AMK does not currently publish a cross-model improvement claim. The evaluation harness is infrastructure; results must be collected before any claim is made.
