---
name: problem-framing
description: Use when a request is ambiguous, multi-part, underspecified, contains overlapping categories, or needs decomposition into distinct questions, constraints, and success conditions before action.
---

# Problem Framing

Turn a vague request into a bounded problem representation that an agent or person can act on.

## Procedure

1. **Restate the outcome.** Express the desired end state in one sentence, preserving the user's intent.
2. **Separate facts from assumptions.** Label what is observed, user-specified, inferred, and unknown.
3. **Set boundaries.** Record goals, non-goals, constraints, stakeholders, time horizon, and what would count as failure.
4. **Choose a decomposition dimension.** Examples: lifecycle stage, user journey, system layer, decision criterion, or data flow.
5. **Use MECE as a check, not a ritual.** Look for overlap and omissions among categories. If categories cannot be mutually exclusive, say why and use an explicit primary dimension.
6. **Break work into answerable parts.** Use Plan-and-Solve-style decomposition for multi-step work. Keep subtasks small enough to verify.
7. **Use branching only when valuable.** Tree-of-Thoughts-style alternative generation is appropriate for hard search/strategy problems with meaningful alternatives. Compare branches against constraints and stop when further search has low expected value.
8. **Identify the critical unknown.** Ask one question only when its answer would materially change the solution. Otherwise state a reversible assumption.
9. **Define a completion test.** Make success observable before execution.
10. **Validate the decomposition.** For structured problem maps, use [scripts/validate_decomposition.py](scripts/validate_decomposition.py).

## Output

For a non-trivial task, produce:
- outcome and scope
- goals / non-goals
- constraints
- assumptions and unknowns
- non-overlapping workstreams (or explain unavoidable overlap)
- dependencies and key questions
- acceptance conditions

## Boundaries

- Do not decompose trivial tasks into artificial workstreams.
- Exhaustive coverage is always relative to a stated scope; do not claim universal completeness.
- MECE is a practitioner analysis heuristic, not a formal guarantee that no issue was missed.
- A plan is a hypothesis about work, not proof that the work is feasible.
- Do not output hidden chain-of-thought; provide conclusions and concise rationale.
