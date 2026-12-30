---
name: quality-rubric
description: Use when an artifact, answer, plan, implementation, proposal, or agent result needs to be evaluated consistently against explicit requirements, acceptance criteria, or weighted quality dimensions.
---

# Quality Rubric

Evaluate against criteria that are relevant to the task—not against generic standards chosen after seeing the result.

## Procedure

1. Extract acceptance criteria from the user request, spec, domain standards, and safety constraints.
2. Separate **gates** (must pass) from **scored dimensions** (quality can vary).
3. Define each criterion before scoring: what is measured, what evidence counts, and what a 0–4 score means.
4. Choose weights that reflect the task's priorities. Make weights explicit.
5. Score each criterion using observed evidence. Cite a file, test, source, output, or concrete example.
6. Mark missing evidence as unknown or failed; do not award points based on confident prose.
7. Apply mandatory gates and the overall threshold. A high average cannot compensate for a failed critical gate.
8. Produce prioritized improvements tied to the lowest-scoring or gate-failing criteria.
9. Use [scripts/score_rubric.py](scripts/score_rubric.py) for weighted arithmetic and gate checks.

## 0–4 scale

- 0: absent or materially incorrect
- 1: major deficiencies
- 2: partially meets; important gaps remain
- 3: meets the criterion
- 4: exceeds the criterion with clear evidence

Weights are normalized by the helper. The default passing threshold is 75/100, but the evaluator must choose a threshold suited to the task.

## Boundaries

- A score is not a substitute for evidence.
- Avoid false precision and criteria that cannot be observed.
- Do not let the same property be counted repeatedly under different names.
- Evaluators can be biased; use independent human review for high-impact decisions.
