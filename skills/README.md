# Skill catalog

Install one skill folder at a time or copy the entire catalog into a compatible Agent Skills directory.

| Skill | Use when | Resources |
|---|---|---|
| [method-router](method-router/SKILL.md) | Several methods might apply and selecting the smallest useful set matters | `references/routing-guide.md` |
| [problem-framing](problem-framing/SKILL.md) | A task is ambiguous, multi-part, or needs decomposition | `scripts/validate_decomposition.py` |
| [decision-loop](decision-loop/SKILL.md) | Evidence must be observed, interpreted, converted into a decision, and acted on | `assets/decision-record.md` |
| [execution-planning](execution-planning/SKILL.md) | A goal requires multiple tasks, dependencies, or milestones | `scripts/validate_plan.py` |
| [premortem-risk](premortem-risk/SKILL.md) | A project/action has meaningful failure modes or downside | `scripts/risk_matrix.py` |
| [evidence-verification](evidence-verification/SKILL.md) | An answer/report contains factual claims that need support | `scripts/validate_claims.py` |
| [quality-rubric](quality-rubric/SKILL.md) | An output needs explicit criteria, scoring, or release gates | `scripts/score_rubric.py` |
| [iterative-refinement](iterative-refinement/SKILL.md) | Feedback or test results are available and an output needs improvement | No provider-specific script |
| [clear-communication](clear-communication/SKILL.md) | A result must be concise, audience-aware, and easy to act on | `assets/output-contract.md` |

Do not activate the whole catalog by default. The method-router is optional; an agent can use a specific skill directly.
