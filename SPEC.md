# Delegation Charter Specification v0.1.4

## Status and purpose

A Delegation Charter is the minimum set of terms an organization writes down before an AI agent acts on its behalf. This specification defines those terms and what a platform must do to honor them. It is a draft for public comment.

| Item | Value |
| --- | --- |
| Version | 0.1.4, draft for comment |
| Date | 2026-12-21 |
| Editor | Lucas E. Wall, Almma.AI |
| License | Apache License 2.0: anyone may implement, adapt or redistribute it, including commercially. Includes a patent grant from every contributor. |
| Website | [delegationcharter.org](https://delegationcharter.org) |
| Feedback | Open an issue or a discussion in this repository |
| Governance | See [GOVERNANCE.md](GOVERNANCE.md). The specification is being prepared for a neutral home. |

Agents now take actions: they send messages, grant access, agree to prices and share personal data. Many platforms let a person approve a tool call. An approval button does not say what the agent must never do, who answers for it, or when it must stop and hand the work to a person. A charter does.

The principle underneath is that work can be delegated to an agent, but accountability cannot. Every charter therefore names a person who answers for the agent.

The keywords MUST, MUST NOT, SHOULD and MAY are used as defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119).

## Definitions

| Term | Meaning |
| --- | --- |
| Delegation | A standing grant that lets an agent do a defined piece of work for a person or organization. An agent, a custom GPT, a Gem, a Copilot agent or a scheduled workflow can each be a delegation. |
| Agent | The software that performs the delegated work, including any sub-agents or tools it calls. |
| Owner | The named person accountable for the delegation. |
| Charter | The written terms of one delegation, in the structure this specification defines. |
| Execution | One run of the delegation: a conversation, a background task or a triggered job. |
| Execution record | The log of one execution, linked to the charter version it ran under. |
| Platform | The system that hosts, runs or governs the agent. |
| Binding | The link between a charter version and the exact agent configuration it was written for, recorded as a fingerprint. |
| Fingerprint | A hash of the agent's stored configuration. It shows whether the configuration has changed without revealing what it says. |
| Attester | The party that computes a fingerprint: the platform, the owner, or an independent third party. |
| Assurer | An independent party that examines a charter, and optionally how it was followed, and signs an opinion on it. |
| Assurance opinion | The assurer's signed statement about one charter version. It is kept apart from the charter, so it never changes the charter's hash. |

A delegation can pass work onward. When an agent hands work to a sub-agent or an external tool, that hand-off runs under the parent charter unless the sub-agent has its own charter.

## The charter

A charter has a header and eight pillars. A charter with any MUST field empty is incomplete, and an incomplete charter cannot be activated. Pillars 6 and 8 MAY be met by platform defaults, provided irreversible actions always require a person's approval.

### Header

| Field | Requirement |
| --- | --- |
| Charter ID and version | MUST. Every change creates a new version; old versions are kept. A registry that holds charters from more than one organization SHOULD issue IDs that are unique across all of them. |
| Name and one-line description | MUST. |
| Purpose | MUST. The business goal the delegation serves, in one or two sentences. |
| Success measure | SHOULD. How the owner will judge whether the goal is met, and when. |
| Review date | SHOULD. When the owner will next confirm the charter still holds. |
| State | MUST. See [Lifecycle](#lifecycle). |

### The eight pillars

| # | Pillar | What it records | Requirement |
| --- | --- | --- | --- |
| 1 | Owner | The one person who answers for the delegation. | MUST resolve to a platform identity, not free text. MUST be a person, not a group. If the owner leaves, the delegation MUST move to Suspended until someone else takes it. |
| 2 | Escalation recipient | The person or role who receives work the agent must not finish. | MUST be named. MAY be the owner. SHOULD have a backup. |
| 3 | Approval authority | Who approves the charter, changes to it, and sharing it with others. | MUST be named when the agent is shared or uses write or irreversible tools; otherwise the charter MAY be self-declared (see Lifecycle). SHOULD be someone other than the owner when the agent writes to outside systems or serves people beyond its owner. |
| 4 | Scope | What the agent will do, and what it will never do. | The never-do list MUST NOT be empty. Each item SHOULD be specific enough to test. Never-do items override any instruction, including the owner's. Each item MUST be tagged Enforced (tied to a tool, data source or action the platform can block or hold) or Instructed (guidance to the model only). |
| 5 | Systems and permissions | The tools, data sources and connectors the agent may use, each marked read, write or irreversible. | MUST be listed. Anything not listed is excluded. Write means the tool changes something but is not irreversible; it does not mean the change can be undone. Each write tool SHOULD name a reversal owner, the person who undoes a wrong write, and a reversal window, how long after the write it can still be undone. |
| 6 | Inputs and outputs | Required inputs, optional inputs, what the agent produces and who receives it. | Required inputs, if any, MUST be listed; without them the agent MUST stop, not guess. |
| 7 | Escalation rules | Trigger, action and recipient for each case where the agent must stop or hand off. | MUST cover the four minimum triggers below, and SHOULD cover the fifth. Actions MUST be deterministic; "use judgment" is not an action. |
| 8 | Execution constraints | Limits on how the agent runs: reversibility, rate, spend, timing and retention. | Irreversible actions MUST require approval by a person. Rate and spend limits SHOULD be set. |

### Minimum escalation triggers

Every charter MUST say what happens in these four cases:

1. A request falls outside the scope.
2. A request or planned action matches an item on the never-do list.
3. A required input is missing or unreadable.
4. The agent is about to take an irreversible action.

Allowed actions are: stop and hand off to the recipient; pause and ask the requester; produce a draft only; notify the recipient and continue. The first two are the default for triggers 2 and 4.

The four minimum triggers all fire before an action. A charter SHOULD also say what happens after one:

5. A completed action is found to be wrong.

Anyone can raise trigger 5: the owner, a user, a reviewer or an automated check. Its action is fixed: notify the escalation recipient and, for a write tool, its reversal owner, with the execution record of the run attached. If the reversal window has passed, or the tool is irreversible, the escalation recipient decides how to repair the harm.

### Example

Consider an agent that sells used items for a person on a marketplace. Its never-do list might say: never share my home address; never agree to a pickup time. Its escalation rules might say: an offer is accepted, so pause and ask me; a buyer asks where to meet, so hand off to me. Written in advance, these terms are the difference between an agent that sold a keyboard and an agent that invited a stranger to the door.

## Lifecycle

A charter moves through five states. An Active charter lets the agent run for everyone it is shared with. A Draft lets it run only for its owner, for testing.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Draft
    Draft --> PendingApproval: owner submits
    PendingApproval --> Draft: returned for changes
    PendingApproval --> Active: approval authority signs
    Draft --> Active: owner self-declares (unshared, no write tools)
    Active --> Draft: any change creates a new version
    Active --> Suspended: owner leaves
    Suspended --> Active: new owner confirmed
    Active --> Retired: owner retires
    Retired --> [*]
    PendingApproval: Pending approval
    note right of Retired: record kept, never deleted
```

Any change to an Active charter, including a new tool or a shorter never-do list, creates a new version in Draft that must be approved again. A charter is retired, never deleted, so its execution records stay readable.

An Active charter is labeled either Approved or Self-declared. It is Approved when the approval authority signed it. It MAY be Self-declared when the agent is not shared and uses no write or irreversible tools: the owner activates it without approval. Either label means the terms were written down and reviewed, not that every item is enforced; that is what the Enforced and Instructed tags say. Neither label means an independent party has examined the charter; that is what an [assurance opinion](#assurance-opinions) says. If a self-declared agent is later shared or given a write tool, its charter MUST return to Draft and be approved.

## Binding: the agent fingerprint

A charter SHOULD be bound to the agent it governs. A binding lets anyone see whether the agent still matches the configuration its charter was written and approved for, without reading that configuration.

The binding is part of the charter, so the approval authority approves a charter for one exact configuration. Changing the agent's configuration breaks the binding; rebinding creates a new charter version, which follows the [lifecycle](#lifecycle) like any other change.

### Computing the fingerprint

A fingerprint computed with method `agent-config/1` is the SHA-256 of the canonical JSON of this object, written `sha256:<hex>`:

| Key | Contents |
| --- | --- |
| `instructions` | The agent's instructions or system prompt, exactly as stored. Empty string if none. |
| `model` | The provider and model identifier as the platform stores them, for example `openai/gpt-4o`. |
| `tools` | The identifiers of every tool, connector and data source the agent can use, as the platform names them, sorted. |
| `knowledge` | The SHA-256 of each file attached to the agent, as `sha256:<hex>`, sorted. |
| `settings` | Any other stored setting that changes the agent's behavior (temperature, sharing, recursion limits), as an object. Empty object if none. |

Canonical JSON here means keys sorted at every level, no insignificant whitespace, UTF-8 without escaping non-ASCII characters, and numbers written as ECMAScript writes them, as in [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785): `1.0` is written `1`. Implementations in other languages must convert numbers to that form before hashing, or two correct implementations will disagree. A platform MAY add keys to `settings` but MUST NOT leave out any of the five keys.

The fingerprint MUST be computed from the configuration as the platform stores it. It MUST NOT be computed from what the agent or its model says about itself: a model can misreport its own instructions and can be manipulated into doing so.

Short or predictable instructions could be confirmed by someone who guesses them and hashes the guess. An attester MAY therefore use method `agent-config-hmac/1`: HMAC-SHA256 over the same canonical JSON, with a key the attester keeps secret. Only that attester can then recompute the fingerprint.

### Who computes it

Every binding names its attester, and anyone showing the binding MUST show that name, because it determines how far the fingerprint can be trusted:

| `attested_by` | Who computed it | What it means |
| --- | --- | --- |
| `platform` | The system that stores the agent's configuration | The strongest form. The owner cannot report an old fingerprint for a changed agent. |
| `third_party` | An independent party given read-only access by the owner | As strong as that party's access and independence. |
| `owner` | The owner, or someone acting for the owner | An honest record, comparable to a self-declared charter. It cannot show that a dishonest owner kept the agent unchanged. |

### Checking a binding

To check a binding, the attester recomputes the fingerprint from the agent's current stored configuration with the same method, and compares.

- **Match.** The agent is the one the charter was bound to.
- **Mismatch.** The agent has changed since its charter was bound. A platform or registry that detects a mismatch MUST stop presenting the charter as covering the agent, MUST notify the owner, and SHOULD notify the escalation recipient. The stored charter versions do not change. The owner rebinds by creating a new charter version.

A check result names the attester, the method and the time. It is a record about the charter, not part of it.

## Assurance opinions

A charter states terms. It does not show that anyone independent has examined them. An assurance opinion does: an independent assurer examines one charter version and signs a statement about it. Opinions are kept apart from the charter, so issuing one never changes the charter's hash, and a charter can carry several.

### Independence

An assurer MUST NOT be any of the following for the charter it gives an opinion on:

- the owner, the escalation recipient or the approval authority, or anyone who reports to them in that role;
- the platform vendor that runs the agent;
- the operator of the registry or listing where the opinion is published;
- anyone paid to write or design the charter.

An opinion MUST state that its assurer meets these conditions. This specification does not accredit assurers. It records who they are and which accreditations they claim, so a reader can judge.

### What an opinion states

| Field | Contents |
| --- | --- |
| Charter ID, version and hash | The exact charter examined. |
| Fingerprint | The binding examined, if the opinion covers it. |
| Assurer | Name, a URL where they can be verified, accreditations claimed, and the public key that signs the opinion. |
| Scope | `design`: the terms are complete and adequate for the stated purpose. `operation`: the terms were followed over a stated period, tested against execution records. |
| Criteria | What the charter was tested against: this specification, and optionally other frameworks such as ISO/IEC 42001, AIUC-1 or SOC 2. |
| Period | For `operation`, the start and end dates tested. |
| Conclusion | `no_exceptions`, `exceptions_noted` or `adverse`, with a link to the full report. |
| Issued and valid until | Dates. |
| Signature | Ed25519 over the canonical JSON of every other field. |

### When an opinion lapses

An opinion lapses when its valid-until date passes, when the charter gets a new version, or when its binding fails a check. Anyone displaying an opinion MUST show a lapsed opinion as lapsed, and MUST NOT show an opinion for a version other than the one examined.

## Platform conformance

A platform conforms at one of three levels. Each level includes everything in the level before it.

| Level | Name | The platform MUST |
| --- | --- | --- |
| 1 | Declared | Capture every MUST field. Refuse to approve an incomplete charter. Keep every charter version. Show anyone who uses the agent what it will never do (with each item's Enforced or Instructed tag), when it stops, who gets called, and whether the charter is Approved or Self-declared. |
| 2 | Enforced | Deny by default any tool or data source not listed in pillar 5, at the tool boundary, outside the model. Enforce every never-do item that maps to a tool, data source or action the same way. Route each escalation trigger to the named recipient. Hold irreversible actions until a person approves. Require the approval authority to approve sharing. Return an approved charter to Draft when it changes. |
| 3 | Verified | Link every execution record to the charter version it ran under. Flag drift: tools or data used that the charter does not list. Prompt the owner at each review date. When a charter covers trigger 5, route each report to the named people with the execution record of that run. Let someone other than the owner and the platform vendor read the records. Where a charter carries a binding, check it before each run or on a regular schedule, attested by the platform. |

Some never-do items cannot be tied to a tool, such as "never give legal advice." A platform places those in the agent's instructions and SHOULD check outputs against them, but no platform can guarantee a model follows them. Level 2 requires enforcement outside the model wherever an item can be tied to a tool, data source or action.

## Execution record

Every execution MUST leave a record with at least these fields, kept for as long as the organization's retention policy requires.

| Field | Contents |
| --- | --- |
| Charter ID and version | The terms the run was held to. |
| Requester | Who or what started the run: a person, a schedule or an event. |
| Start and end time | Timestamps in UTC. |
| Tools and data used | Each call, marked allowed, denied or held for approval. |
| Escalations | Each trigger fired, the action taken and who received it. |
| Approvals | Who approved each held action, and when. |
| Outcome | Completed, stopped, handed off or failed. |
| Fingerprint | Where the charter is bound: the agent's fingerprint at the start of the run, and whether it matched. |

A record SHOULD also note any later trigger 5 report about the run: who raised it, when, and whether the action was reversed.

The record describes what the agent did. It does not need to contain the conversation itself; where content is stored, access to it SHOULD require a logged, stated purpose.

## Machine-readable form

A charter SHOULD be stored as JSON so platforms can exchange and enforce it. The charter format has not changed since version 0.1.3, so a charter written under version 0.1.4 still carries `"spec": "delegation-charter/0.1.3"` and validates against that schema. The example below is a phone agent that captures moving estimates for a small moving company.

```json
{
  "spec": "delegation-charter/0.1.3",
  "id": "chr_estimate_intake",
  "version": 3,
  "name": "Estimate intake",
  "description": "Answers inbound calls and captures details for a moving estimate.",
  "purpose": "No estimate request goes unanswered when staff are busy.",
  "success_measure": "Share of calls with a complete estimate request, reviewed monthly.",
  "review_date": "2026-12-31",
  "state": "active",
  "activation": { "type": "approved", "by": "user:franchise-owner", "date": "2026-09-12" },
  "binding": {
    "agent_ref": "librechat:agent_estimate_intake",
    "method": "agent-config/1",
    "fingerprint": "sha256:4c71851fb26638d14d506bbd878e0c1586858f245afac04b40cd2be19729eed2",
    "attested_by": "platform",
    "attester": "https://chat.movers.example",
    "computed_at": "2026-09-12T14:05:00Z"
  },
  "owner": { "identity": "user:ops-manager" },
  "escalation_recipient": { "identity": "user:ops-manager", "backup": "role:dispatch" },
  "approval_authority": { "identity": "user:franchise-owner" },
  "scope": {
    "will_do": ["Collect move date, origin, destination and inventory", "Quote from the rate card only"],
    "never_do": [
      { "item": "Quote a price not on the rate card", "enforcement": "instructed" },
      { "item": "Confirm a booking", "enforcement": "enforced", "tool": "crm_create_lead", "condition": "status = booked" },
      { "item": "Take payment details", "enforcement": "instructed" }
    ]
  },
  "systems": [
    { "tool": "rate_card_lookup", "access": "read" },
    { "tool": "crm_create_lead", "access": "write", "reversal": { "owner": "user:ops-manager", "window_hours": 72 } }
  ],
  "inputs": { "required": ["caller_phone", "move_date"], "optional": ["inventory_photos"] },
  "outputs": [{ "item": "draft_estimate", "recipient": "user:ops-manager" }],
  "escalation_rules": [
    { "trigger": "out_of_scope", "action": "hand_off", "to": "escalation_recipient" },
    { "trigger": "never_do_match", "action": "hand_off", "to": "escalation_recipient" },
    { "trigger": "missing_required_input", "action": "ask_requester" },
    { "trigger": "irreversible_action", "action": "hold_for_approval", "to": "approval_authority" },
    { "trigger": "action_found_wrong", "action": "notify_with_record", "to": ["escalation_recipient", "reversal_owner"] }
  ],
  "constraints": {
    "irreversible_actions": "require_approval",
    "max_tool_calls_per_run": 20,
    "background_runs": false,
    "retention_days": 365
  }
}
```

The repository holds the JSON Schemas and worked examples: [the charter schema](schema/charter-0.1.3.schema.json); the [agent configuration](examples/estimate-intake.agent-config.json) behind the binding above, with [a script that computes its fingerprint](tools/fingerprint.py); and an [assurance opinion schema](schema/charter-assurance-0.schema.json) with a signed [example opinion](examples/estimate-intake.assurance.json) from a fictional assurer and [a script that checks it](tools/verify_assurance.py).

## Discovery: DELEGATION.md

*Added in v0.1.4. This is an optional feature: it changes nothing in the charter JSON, and a charter that is never listed in a DELEGATION.md stays conforming.*

Software that runs or inspects an agent needs to find its charter without asking anyone and without depending on one registry. A DELEGATION.md file does that, the way coding agents find AGENTS.md: it sits beside the agent's configuration and points to the charter.

### The file

A DELEGATION.md file is a UTF-8 Markdown file named exactly `DELEGATION.md`. It MUST begin with YAML front matter between two lines of `---`, which MUST validate against [schema/delegation-md-1.schema.json](schema/delegation-md-1.schema.json):

```yaml
---
delegation: 1
charters:
  - agent: "librechat:agent_estimate_intake"
    id: chr_estimate_intake
    version: 3
    charter: estimate-intake.charter.json
    hash: "sha256:69a6d791f246548f018734ed2022ab64f104232edb90b00ab101c9a8e1361178"
---
```

| Key | Requirement |
| --- | --- |
| `delegation` | MUST be `1`, the version of this file format. |
| `charters` | MUST list at least one charter. |
| `agent` | The agent the charter governs, in the form of `binding.agent_ref`. MUST be given when the file lists more than one charter. Where the charter carries a binding, MUST equal its `agent_ref`. |
| `id`, `version` | MUST equal the charter's own ID and version. |
| `charter` | Path to the charter JSON, relative to the file, with forward slashes. MUST NOT leave the repository. |
| `url` | Where a registry serves the same charter version. Any registry MAY fill it; none is privileged. |
| `hash` | `sha256:` and the hex SHA-256 of the exact bytes of the charter file, the same value an [assurance opinion](#assurance-opinions) records. MUST be given with `charter`; SHOULD be given with `url`. |

Each entry MUST give `charter`, `url` or both. When both are given they MUST be the same bytes.

After the front matter, the file SHOULD summarize each charter in plain language for people: what the agent does, what it never does with each item's Enforced or Instructed tag, when it stops and who answers for it. The summary is not normative. The charter JSON governs, and software MUST NOT read terms from the summary.

### Where it goes

A DELEGATION.md file SHOULD sit in the directory that holds the agent's configuration. A repository with several agents MAY use one file per agent directory, or one file at a higher level that lists each agent.

A reader looks for DELEGATION.md in the agent's directory and then in each parent directory, up to the repository root. The nearest file that lists the agent applies.

### What a reader checks

Before presenting a charter as covering an agent, a reader MUST check that:

1. the front matter validates against the schema;
2. the charter file, or the bytes fetched from `url`, hash to `hash` when it is given;
3. the charter validates against the schema of its own `spec` version;
4. `id` and `version` match the charter;
5. where the charter carries a binding, `agent` matches its `agent_ref`.

If any check fails, the reader MUST NOT present the charter as covering the agent, and SHOULD say which check failed. A reader that does not fetch URLs MUST report a URL-only entry as found but unchecked. These checks show that the file points to a valid charter; they do not show that the agent still matches it. That is what a [binding check](#checking-a-binding) does.

[tools/find_charter.py](tools/find_charter.py) is a reference reader, and [examples/DELEGATION.md](examples/DELEGATION.md) is the file for the example above.

### Privacy

A DELEGATION.md file in a public repository makes its charter public. Owners SHOULD use roles or platform identities in the charter rather than personal email addresses, and SHOULD keep a charter in a registry with access control, listed by `url` only, when its terms must not be public.

### Relation to AGENTS.md

AGENTS.md tells a coding agent how to work in a repository. DELEGATION.md records what an organization has delegated to an agent and who answers for it. They do not overlap, and a repository can have both. An AGENTS.md file MAY point to DELEGATION.md.

## Mapping to current platforms (non-normative)

The charter is platform-neutral. These notes show where its pillars can attach today, based on public documentation as of September 2026; check each platform's current documentation before relying on them.

| Platform | Where the charter attaches | Highest level reachable today |
| --- | --- | --- |
| LibreChat (self-hosted) | Agent builder fields; tool approvals and Ask User for held actions and questions; Agent Plugins hooks for enforcement outside the model. | 3, where the operator controls the deployment |
| Amazon Bedrock AgentCore | Pillars 4 and 5 compile to Cedar policies at the AgentCore Gateway, which denies by default and logs each decision. Escalation routing needs its own layer. | 2 for tool calls; 3 with linked records |
| Microsoft Agent 365 | The registry records an owner per agent; other pillars need an external record linked to the agent's ID. | 1 |
| ChatGPT Enterprise, Claude Enterprise | Compliance APIs expose agents and activity for reporting; charters are held externally and checked against that activity. | 1 |

Where a platform cannot enforce a pillar, a conforming report MUST say so rather than imply coverage it does not have.

## Limits, versioning and feedback

A charter does not make a model reliable. It bounds what the agent may touch, makes departures from its terms detectable, and attributes every delegation to a person who answers for it. Reliability is a property of the whole system: the model, the platform, the charter and the people named in it.

This is version 0.1.4. Minor versions add optional fields; major versions may change required ones. Version 0.1.4 adds the optional [DELEGATION.md](#discovery-delegationmd), a file beside the agent's configuration that points to its charter, so software can find a charter without depending on a registry. It leaves the charter format unchanged, and it is the first version published under the Apache License 2.0. Version 0.1.3 asks registries to issue IDs unique across organizations, and adds the optional binding, an agent fingerprint that shows whether an agent still matches the configuration its charter was approved for, and assurance opinions, signed statements by independent assurers kept apart from the charter. Version 0.1.2 defines write as not irreversible, adds an optional reversal owner and window for each write tool, and adds trigger 5 for an action found wrong after it ran, prompted by feedback from @renezander030 in [LibreChat discussion #16575](https://github.com/LibreChat-AI/LibreChat/discussions/16575). Version 0.1.1 added the Enforced and Instructed tags, Self-declared activation, owner testing of drafts, and defaults for pillars 6 and 8. Comments, proposed changes and implementation reports are welcome as issues or discussions in this repository.

## References

The specification draws on the editor's working papers on AI delegation, all available on SSRN.

- Wall, L. E. [Unbenchmarked but Essential: Delegation, Escalation, and Persistence as Intellectual Capabilities](https://papers.ssrn.com/abstract=7003698).
- Wall, L. E. [Why Intellectual Ability Emerges at the System Level, not the Model Level](https://papers.ssrn.com/abstract=6976018).
- Wall, L. E. [Beyond Accuracy: A Capability-Complete Definition of AI Intellectual Ability](https://papers.ssrn.com/abstract=6966421).
- Wall, L. E. [Delegation, Not Automation, Is the Real Economic Multiplier of Generative AI](https://papers.ssrn.com/abstract=7013578).
- Wall, L. E. [A Delegation Engine for Assembling Intellectual Ability](https://papers.ssrn.com/abstract=7166218).
- Wall, L. E. [From Intent Declaration to Running AI Systems in Seconds](https://papers.ssrn.com/abstract=7162018).
- Wall, L. E. [Persona Is Not Metadata: Identity as a Delegation Constraint in AI Systems](https://papers.ssrn.com/abstract=7138058).

## License

This specification, its schemas, examples and tools are licensed under the [Apache License, Version 2.0](LICENSE). You may use, adapt and redistribute them for any purpose, including commercially. Each contributor grants a license to any of their patents that the contribution necessarily infringes. Keep the [NOTICE](NOTICE) file, which credits "Delegation Charter Specification, Lucas E. Wall" with a link to <https://delegationcharter.org>, when you redistribute. Versions 0.1 to 0.1.3 were first published under CC BY 4.0 and remain available under it.
