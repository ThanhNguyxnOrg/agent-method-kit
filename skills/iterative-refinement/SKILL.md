---
name: iterative-refinement
description: Use when test results, user feedback, reviewer comments, rubric findings, or external verification identify a concrete deficiency that can be corrected and rechecked.
---

# Iterative Refinement

Refine an artifact against specific feedback. Reflection is useful for generating a hypothesis; evidence determines whether the change worked.

## Procedure

1. Capture the original output, version, and acceptance criteria.
2. Collect actionable feedback. Prefer failed tests, exact user observations, reviewer findings, source conflicts, or rubric gaps over vague self-criticism.
3. Classify each finding by impact, confidence, and whether it is in scope.
4. Identify the smallest change that addresses the cause, not merely the symptom.
5. Predict the expected effect and define a verification check before editing.
6. Make one coherent change set.
7. Re-run the relevant failing check and the regression suite. For code, use test-first development when a behavior can be tested.
8. Compare the new output with the previous version against the same criteria.
9. Stop when acceptance conditions are met, improvements plateau, or further changes introduce more risk than value.
10. Record unresolved findings and reasons for deferral.

## Feedback loop

Generate → inspect against criteria → obtain independent or external feedback → revise → verify → stop or repeat.

## Boundaries

- Self-critique alone is not independent evidence.
- Do not keep iterating just to appear thorough.
- Do not change evaluation criteria after seeing a score to manufacture improvement.
- Preserve correct behavior; inspect regressions.
- When feedback conflicts, resolve it against the user's goal, authoritative requirements, and observed behavior rather than accepting every suggestion.
