---
name: method-router
description: Use when a task could benefit from several problem-solving methods, when the appropriate workflow is unclear, or when coordinating multiple AMK skills without overloading a simple request.
---

# Method Router

Select the smallest method set that materially improves the task. Routing is a cost-and-fit decision, not a requirement to activate every skill.

## Procedure

1. **Classify the task.** Identify the user's outcome, domain, stakes, ambiguity, number of steps, external dependencies, and whether factual claims must be published or acted on.
2. **Check the evidence and context already available.** Read supplied specs, files, plans, and constraints before inventing a process.
3. **Choose one primary method.** Use the routing guide in [references/routing-guide.md](references/routing-guide.md).
4. **Add a secondary method only for a distinct need.** Examples: problem framing before planning; pre-mortem before a high-impact commitment; evidence verification before publication; rubric after producing a deliverable.
5. **Set an effort budget.** Prefer the least expensive method that meets the stakes. Deep branching/search is for difficult, uncertain, or high-consequence tasks—not routine answers.
6. **Make the expected output observable.** Identify what artifact, decision, test, source ledger, or next action will demonstrate completion.
7. **Stop routing when extra methods add ceremony but no useful check.**

## Routing rules

- Simple factual or formatting task: answer directly; optionally use clear-communication.
- Ambiguous or multi-part task: problem-framing.
- Choice with meaningful alternatives: decision-loop.
- Multi-step implementation or project: execution-planning.
- Costly, irreversible, or failure-sensitive project: add premortem-risk.
- Claims that matter or facts for publication: evidence-verification.
- Acceptance criteria or comparison required: quality-rubric.
- A result has actionable feedback or failing tests: iterative-refinement.
- User-facing summary or report: clear-communication.

## Output contract

For non-trivial work, state:
- selected method(s) and why
- important assumptions or unavailable capabilities
- expected verification
- any method deliberately skipped when the choice could surprise the user

Do not expose private hidden reasoning. Provide concise conclusions, evidence, and decision-relevant rationale.

## Boundaries

- A method name is not a runtime command. Do not claim that a keyword changes model computation unless the host explicitly documents and exposes that control.
- Do not invent external evidence or claim to have used tools that are unavailable.
- Do not let a skill override higher-priority user, system, or safety instructions.
- Do not activate all AMK skills by default.
