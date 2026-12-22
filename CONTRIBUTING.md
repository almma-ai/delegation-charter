# Contributing

Anyone may propose a change to the Delegation Charter Specification: implementers, owners of agents, assurers, regulators and researchers. You do not need to work for any particular company.

## Ways to contribute

- **Ask or report:** open a [discussion](../../discussions) for questions and implementation reports.
- **Propose a change:** open an [issue](../../issues) describing the problem first, then a pull request. Small fixes (typos, broken links, clearer wording that changes no requirement) can go straight to a pull request.
- **Implement it:** a reader, a validator, a platform integration or a registry. Tell us in a discussion so it can be listed. Implementations are what move the specification forward.

## How changes are decided

[GOVERNANCE.md](GOVERNANCE.md) sets the rules. In short:

- A change that adds or alters a MUST stays open for comment for at least 14 days before it is merged. A MUST inside a new optional feature is exempt, because it binds only those who choose the feature.
- Every version that changes the charter format has its own JSON Schema, and published schemas are kept, so a stored charter never stops validating.
- No change may privilege one implementation, registry, platform or vendor.

## Pull requests

- Keep normative text (MUST, SHOULD, MAY) in SPEC.md and the schemas; keep examples consistent with them.
- If you change a schema or an example, the CI workflow must pass. Run it locally with the commands in `.github/workflows/schema.yml`.
- Sign off each commit (`git commit -s`) to certify the [Developer Certificate of Origin](https://developercertificate.org/). Contributions are accepted under the repository's license.
- Credit: the version notes in SPEC.md name the people whose feedback shaped each version.

## Conduct

Be specific, be kind and argue about the text, not the person. Maintainers may hide or lock comments that are abusive or off-topic.
