# Delegation Charter

An open specification for the terms an organization writes down before an AI agent acts on its behalf: what the agent will never do, when it stops, and who answers for it.

**Read the specification: [SPEC.md](SPEC.md)** (v0.1.4, draft for comment) · Website: [delegationcharter.org](https://delegationcharter.org)

**Validate a charter:** [schema/charter-0.1.3.schema.json](schema/charter-0.1.3.schema.json) (JSON Schema 2020-12). Version 0.1.4 did not change the charter format, so 0.1.3 is the current schema; earlier versions keep their own schema files. A draft may leave MUST fields empty; any other state must fill them. The example in SPEC.md is in [examples/](https://github.com/almma-ai/delegation-charter/tree/main/examples), with its agent configuration, its fingerprint and a signed assurance opinion from a fictional assurer.

## In one minute

Every agent gets a charter with eight pillars:

1. **Owner:** the one person who answers for the agent.
2. **Escalation recipient:** who receives work the agent must not finish.
3. **Approval authority:** who approves the charter, its changes and its sharing.
4. **Scope:** what the agent will do, and a never-do list that cannot be empty, each item tagged Enforced or Instructed.
5. **Systems and permissions:** each tool marked read, write or irreversible; anything unlisted is excluded.
6. **Inputs and outputs:** without required inputs, the agent stops rather than guesses.
7. **Escalation rules:** deterministic actions for out-of-scope requests, never-do matches, missing inputs and irreversible actions.
8. **Execution constraints:** irreversible actions always need a person's approval.

Two optional pieces make a charter checkable by others:

- **Binding:** a fingerprint of the agent's stored configuration, so anyone can see whether the agent still matches the one its charter was approved for, without reading its instructions. Each binding says who computed it: the platform, a third party or the owner.
- **Assurance opinions:** signed statements by independent assurers, kept apart from the charter. The registry operator and the platform vendor can't sign them.

**Finding a charter:** put a [DELEGATION.md](examples/DELEGATION.md) file beside the agent's configuration. It points to the charter JSON with its hash and summarizes it for people, so any software can find and check a charter without depending on a registry, the way coding agents find AGENTS.md (added in v0.1.4; [reference reader](tools/find_charter.py)).

Platforms conform at three levels: **Declared** (the terms are captured and shown), **Enforced** (the terms are enforced at the tool boundary, outside the model) and **Verified** (every run is recorded against the charter version it ran under).

## Related

- [librechat-charter-diagnostic](https://github.com/almma-ai/librechat-charter-diagnostic): test a LibreChat deployment against this specification. Every agent against the eight pillars, the deployment against conformance Levels 1–3, with a draft charter per agent.
- [agent-governance-check](https://github.com/almma-ai/agent-governance-check): an anonymous, counts-only audit for comparing deployments (codebook v1.0, frozen so results stay comparable).

## Governance

Almma.AI maintains the specification only until it is contributed to a neutral foundation, once it has implementations and contributors beyond Almma. At that point the specification, its schemas and its name move under the foundation's governance. See [GOVERNANCE.md](GOVERNANCE.md) for how it is run until then, [CONTRIBUTING.md](CONTRIBUTING.md) to propose a change, [MAINTAINERS.md](MAINTAINERS.md) for who maintains it, [ROADMAP.md](ROADMAP.md) for what comes next and [SECURITY.md](SECURITY.md) to report a vulnerability.

## Feedback

Open an [issue](https://github.com/almma-ai/delegation-charter/issues) to propose a change, or a [discussion](https://github.com/almma-ai/delegation-charter/discussions) for questions and implementation reports.

## License and credit

The specification, schemas, examples and tools are licensed under the [Apache License 2.0](LICENSE), which includes a patent grant from every contributor. Use it, adapt it and build on it, including commercially. Please keep the [NOTICE](NOTICE) and credit:

> Delegation Charter Specification, Lucas E. Wall, <https://delegationcharter.org>

Versions 0.1 to 0.1.3 were first published under CC BY 4.0. Code in related repositories, such as reference plugins, is licensed under MIT.
