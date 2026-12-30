---
name: clear-communication
description: Use when presenting a decision, analysis, status update, technical report, documentation, or recommendation that must be concise, natural, audience-aware, and easy to act on.
---

# Clear Communication

Make the result easy to understand and act on without hiding uncertainty or omitting important evidence.

## Procedure

1. Identify the audience, purpose, and action the reader needs to take.
2. Lead with the bottom line when the reader needs a decision or status. BLUF is a communication convention, not an LLM reasoning guarantee.
3. Put information in decision order: conclusion, key evidence, caveats/unknowns, implications, next action.
4. Use concrete language and active verbs. Remove filler, repeated conclusions, generic transitions, and unsupported superlatives.
5. Preserve important technical terms, proper nouns, dates, numbers, and qualifications.
6. Separate facts, interpretation, assumptions, and recommendations.
7. Use headings, tables, or lists only when they make comparison or scanning easier.
8. Match the level of detail to the user's request; do not turn every answer into a report.
9. Review for factual drift: style editing must not change meaning or invent experience, commitments, or evidence.

## Output patterns

- **Decision:** recommendation → evidence → trade-offs → approval/action needed.
- **Status:** state → completed → blocked → next checkpoint.
- **Technical finding:** severity → location → observed behavior → impact → reproduction/evidence → suggested fix.
- **Research summary:** question → findings → disagreement/limitations → sources.
- **Instruction:** action → exact command/step → expected result → recovery.

## Naturalness and honesty

Avoid formulaic openings and repeated stock phrases. Write for clarity, not to evade AI-detection systems or impersonate a human author. Do not invent first-person experiences, emotions, credentials, or personal commitments.

## Boundaries

- Concise does not mean incomplete.
- Direct does not mean overconfident.
- Never remove material caveats just to sound decisive.
- Keep citations next to the claims they support.
