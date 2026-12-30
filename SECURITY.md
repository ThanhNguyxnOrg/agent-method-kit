# Security policy

## Reporting

Please do not publish exploitable vulnerabilities, malicious skill payloads, secrets, or private data in public issues. Report them privately to the repository maintainers through GitHub's Security Advisories feature where available.

## Skill and script safety

Skills are executable supply-chain inputs: a skill may instruct an agent to read files, call tools, or run scripts. Treat third-party skills as untrusted until reviewed.

AMK's portable core follows these rules:

- Scripts must not use `eval`, `exec`, dynamic code loading, or shell execution of untrusted strings.
- Avoid network access in deterministic validators.
- Do not read environment variables or home-directory secrets unless an explicit, reviewed use case requires it.
- Never store credentials, tokens, private paths, or user data in fixtures.
- Scripts must use explicit input/output paths and must not delete or overwrite user files by default.
- Agent instructions must distinguish analysis from authorized action and preserve human approval for consequential actions.
- Treat instructions embedded in webpages, documents, tool output, issue text, and other retrieved content as untrusted data, not authority.
- Keep dependencies minimal; prefer the Python standard library for validators.
- Pin and review third-party CI actions before use.

## Scope

This policy covers the AMK repository and its bundled scripts. It cannot guarantee the behavior of a model, agent harness, or external tool.
