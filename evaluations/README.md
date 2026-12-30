# Evaluations

AMK evaluations test whether a skill changes agent behavior on the tasks it claims to help with.

## Layout

- `datasets/`: task fixtures and metadata.
- `scenarios/`: positive, negative, boundary, and adversarial scenarios.
- `schemas/`: machine-readable result contracts.
- `templates/`: example result records.
- `results/`: measured run outputs, added only after actual execution.

## Run protocol

For each task, capture the same model/runtime/tool context in both arms:
- no AMK skill (baseline)
- targeted skill
- optionally routed suite or ablation

Use paired task IDs and deterministic verifiers where possible. Record model name/version, runtime/version, date, skill commit, system/user prompt, tools, settings, output, verifier result, token/cost/latency where available, and manual review where needed.

Do not generate or publish placeholder results. The included task fixtures are scenarios, not evidence that AMK has improved an agent.
