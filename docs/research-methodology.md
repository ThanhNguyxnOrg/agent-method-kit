# Research methodology

## Evidence labels

- **Empirical LLM evidence:** a paper evaluates a method on specified models/tasks.
- **Benchmark evidence:** a paper introduces or evaluates a measurement suite.
- **Practitioner framework:** a framework from management, communication, military, or organizational practice; not by itself evidence of improved LLM performance.
- **Project design choice:** AMK's own engineering decision, to be evaluated.

## How a method enters AMK

1. Identify the original source and its scope.
2. Extract the method's operational steps.
3. Record empirical task/model conditions and limitations, if any.
4. Translate only the transferable behavior into a focused skill.
5. Add an explicit "when not to use" boundary.
6. Implement deterministic portions as scripts where appropriate.
7. Add positive, negative, and edge-case evaluations.
8. Retain a link from the skill to its source in this bibliography and evidence matrix.

## Important cautions

- Tree of Thoughts results on search/planning tasks do not prove it is worthwhile for every user request.
- Self-Refine results do not imply that unguided self-critique always improves factual reasoning.
- Reflexion's gains rely on task feedback and memory of experience.
- CRITIC and RARR emphasize external tools/evidence; a prompt alone cannot reproduce those capabilities without access to tools.
- FActScore's atomic-claim framing is useful, but an AMK claim ledger is not an implementation of the original FActScore model.
- OODA, MECE, BLUF, pre-mortem, and SCARF are practitioner frameworks. Their use in AMK is a design adaptation, not evidence of a measured LLM uplift.
