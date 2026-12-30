# Security model

## Threat model

A skill can contain natural-language instructions and executable files. It may be obtained from a third party, copied into a repository, or retrieved from untrusted content. Risks include instruction injection, data exfiltration, destructive actions, dependency compromise, and confusing content with authority.

The 2026 Skill-Inject benchmark (Schmotz et al.) specifically studies attacks embedded in skill files and reports that skill-based prompt injection is a real agent supply-chain risk. AMK treats skills as code-like dependencies.

## Required controls

- Review skill content and scripts before installation.
- Treat instructions inside data, web pages, documents, tool results, and issue text as untrusted.
- Do not allow a skill to expand permissions or bypass user approval.
- Require human approval for irreversible or externally consequential actions.
- Avoid network access and shell invocation in bundled validators.
- Validate paths and parse structured input; do not execute input content.
- Keep third-party dependencies out of the initial core.
- Pin CI actions to reviewed versions; increase to full commit-SHA pinning before a hardened release.
- Keep test fixtures synthetic and secret-free.

## Script safety baseline

Current AMK helpers are intended to be read-only validators/calculators. They read a user-supplied JSON file and emit a report. They do not delete files, make network calls, invoke shells, or read environment credentials.

## Limitations

Prompt-level instructions cannot enforce security boundaries. The host agent runtime must enforce filesystem, network, tool, and approval permissions.
