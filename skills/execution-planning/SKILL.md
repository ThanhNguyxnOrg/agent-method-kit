---
name: execution-planning
description: Use when an outcome requires multiple ordered tasks, dependencies, milestones, verification steps, coordination, or a handoff that another agent or person must execute.
---

# Execution Planning

Create an executable plan that preserves the goal and constraints while making progress observable.

## Procedure

1. Define the outcome, scope, non-goals, constraints, and completion conditions.
2. Inspect existing state and reuse existing tools, conventions, and work. Do not plan from assumptions when the repository or supplied files can answer.
3. Decompose work into tasks with unique IDs and concrete deliverables.
4. Record dependencies explicitly. Avoid unnecessary serial dependencies; identify independent tasks.
5. Give each task a verification method with an observable expected result.
6. Identify decision gates, approvals, risks, and rollback points.
7. Estimate effort only at the precision the evidence supports. Mark unknowns rather than inventing certainty.
8. Check the dependency graph with [scripts/validate_plan.py](scripts/validate_plan.py).
9. Execute in dependency order, updating the plan when reality differs. Do not mark a task complete until its verification has run and passed.
10. Close with completed work, deferred work, decisions, and residual risks.

## Task format

Every task should contain:
- stable `id`
- action-oriented `title`
- observable `deliverable`
- `depends_on` list (possibly empty)
- `verification` command or acceptance test
- optional owner, risk, and status

## Boundaries

- A plan is not permission to execute externally consequential actions.
- Do not use a DAG validator as proof that a plan is feasible or correctly scoped.
- Do not create fake precision in estimates.
- Do not hide deferred work in a "complete" status.
- For software changes, prefer test-first implementation and verify actual command output before reporting success.
