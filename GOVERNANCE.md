# Governance

The Delegation Charter Specification is written to become a neutral standard. This file says how it is run today and the commitments that keep that path open.

## Today

- **Editor:** Lucas E. Wall (Almma.AI) edits the specification and merges changes.
- **Changes:** anyone may propose a change as an issue or a pull request. A change that adds or alters a MUST stays open for comment for at least 14 days before it is merged. The wait does not apply to a MUST that sits inside a new optional feature, because it binds only those who choose to use that feature. The version notes in SPEC.md credit the people whose feedback shaped it.
- **Versions:** minor versions add optional fields; major versions may change required ones. Every version that changes the charter format has its own JSON Schema file, and published schemas are kept, so a stored charter never stops validating.
- **License:** the specification is Apache License 2.0, as required by neutral foundations such as the Agentic AI Foundation. Contributions are accepted under the same license, with a `Signed-off-by` line on each commit ([Developer Certificate of Origin](https://developercertificate.org/)).

## Commitments that keep it neutral

1. **No implementation is privileged.** The specification never requires a particular registry, platform, vendor or service, including Almma's. Anything it asks of a registry, any registry can do.
2. **Everything needed to check a charter is public.** The schemas, the fingerprint method and the assurance format are open, so anyone can verify a charter, a binding or an opinion without asking the party that issued it.
3. **Assurance stays independent.** The specification defines who may sign an assurance opinion, and it excludes the registry operator and the platform vendor. It does not accredit assurers.
4. **The name is free to use** for implementations that conform to it, at the level they state.

## Moving to a neutral home

The editor intends to contribute the specification to a neutral foundation once it has implementations and contributors beyond Almma. When that happens, the specification, its schemas and its name move under that foundation's governance, and the editor role becomes one maintainer among others. Until then, these commitments apply.
