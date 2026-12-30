---
name: premortem-risk
description: Use when a project, plan, migration, release, decision, or external action has meaningful downside and the agent should identify plausible failure modes before committing resources or acting.
---

# Pre-mortem Risk Analysis

Imagine the proposed project or decision has failed at a specified future checkpoint. Work backward to identify plausible causes, then convert the useful ones into observable risks and mitigations.

## Procedure

1. Define the plan, scope, success condition, and time horizon.
2. State the pre-mortem assumption: "At [date/checkpoint], this effort failed."
3. Generate failure causes independently before ranking them. Consider technical, operational, human, dependency, security, data, schedule, and adoption causes where relevant.
4. Convert each cause into a risk statement: **Because [cause], [event] may occur, leading to [impact].**
5. For each risk, record an observable early-warning signal, preventive mitigation, contingency, owner, and review trigger.
6. Estimate probability and impact on a 1–5 ordinal scale. Explain the basis; do not present the product as a statistically calibrated probability.
7. Use [scripts/risk_matrix.py](scripts/risk_matrix.py) to calculate consistent priority bands.
8. Revisit the register as evidence changes. Close risks only when the trigger or exposure is no longer present.

## Priority bands used by the helper

- 1–4: low
- 5–9: moderate
- 10–16: high
- 17–25: critical

These are AMK's simple prioritization bands, not a universal risk standard. Adapt thresholds when a domain has an established method.

## Boundaries

- A pre-mortem creates candidate failure modes; it does not predict the future.
- Risk scores are decision aids, not objective measurements.
- Do not invent probability estimates or hide uncertainty.
- Focus on the risks that can change the decision or mitigation plan.
