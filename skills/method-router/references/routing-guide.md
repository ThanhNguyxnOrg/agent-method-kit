# Routing guide

| Observable task condition | Primary skill | Optional companion |
|---|---|---|
| Scope is unclear, task has multiple parts, or categories are tangled | problem-framing | execution-planning |
| Several options and trade-offs must be selected | decision-loop | premortem-risk |
| Work has ordered tasks, owners, dependencies, or acceptance checks | execution-planning | quality-rubric |
| Failure would be costly, difficult to reverse, or likely to affect others | premortem-risk | decision-loop |
| Output contains factual, current, quoted, or externally consequential claims | evidence-verification | clear-communication |
| A deliverable must meet a defined standard | quality-rubric | iterative-refinement |
| Tests, user feedback, or independent review identify deficiencies | iterative-refinement | quality-rubric |
| A concise, decision-ready message/report is required | clear-communication | evidence-verification |

## Cost-sensitive routing

Prefer a single focused skill when it solves the problem. Add a second only when it contributes a different control. Use broad search or branching methods only when:
- the task has multiple plausible solution paths;
- a local greedy choice is risky;
- the cost of a wrong decision is material; or
- evidence shows the initial approach is insufficient.

## Practitioner frameworks vs empirical methods

MECE, BLUF, OODA, pre-mortem, and SCARF are practitioner frameworks. They may be useful checklists, but AMK does not claim that merely prompting them improves all LLM tasks. ReAct, Tree of Thoughts, Plan-and-Solve, and tool-based verification have been studied in specific task settings; their results remain task- and setup-dependent.
