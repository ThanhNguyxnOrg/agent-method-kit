# Architecture

## Product shape

AMK is a catalog of independent Agent Skills plus deterministic helper scripts and an evaluation harness. It is not an agent runtime, model, plugin marketplace, or tool server.

```text
User task
   |
Compatible agent discovers skill descriptions
   |
method-router (only when routing across methods is useful)
   |
One or a few focused skills
   |----------------------|
Agent judgment       Deterministic helper
(contextual)         (schemas, arithmetic, graph checks)
   |----------------------|
Evidence / result / uncertainty
   |
Optional evaluation and feedback loop
```

## Separation of concerns

- **SKILL.md:** activation conditions, method, outputs, boundaries, examples.
- **references/:** detailed method notes and research interpretation loaded on demand.
- **scripts/:** deterministic tasks that can be implemented without model judgment.
- **schemas/:** stable JSON input/output contracts for scripts.
- **assets/:** templates and fixtures.
- **research/:** provenance and evidence mapping.
- **tools/ and tests/:** repository-level validation, catalogs, and evaluation utilities.

## Design choices

### Focused skills

SkillsBench (Li et al., 2026) reports that curated skills improve mean pass rates in its benchmark, but the effect varies by domain and some tasks regress. It also reports that focused 2–3-module skills outperform comprehensive documentation in its evaluated setting. AMK therefore keeps skill boundaries narrow and makes routing selective. These findings are not universal guarantees.

### Agent instructions plus deterministic code

The agent handles semantic judgments, context, and trade-offs. Scripts handle exact calculations, structural validation, schema-like checks, dependency graphs, and aggregation. A passing script cannot prove a semantic claim is true.

### Portable core and adapters

Portable skills avoid mandatory product-specific tool names and shell assumptions. A runtime-specific adapter may explain how a particular harness exposes a tool or skill loader, but it must not be required for the core method.

### Progressive disclosure

Descriptions should make activation discoverable. The main skill stays concise; long references and scripts are loaded only when needed. This follows the Agent Skills open format.

## No hidden runtime magic

AMK does not promise deeper model reasoning by inserting magic tokens. Deep-analysis behavior is a workflow preference; actual reasoning effort depends on model and harness capabilities.
