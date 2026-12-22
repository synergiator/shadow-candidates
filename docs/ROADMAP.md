# Roadmap

This repository is currently **data plus a checker**: candidate manifests, an
evidence page per candidate, a JSON schema, a policy file and one standard-library
Python script. Everything it claims to do, it does today.

## Deferred: the publisher CLI

An earlier plan described a standalone CLI wrapping the whole lifecycle. It was
never implemented, and the documentation for it described software that did not
exist, so it was removed. The intent is recorded here so it is not lost.

Milestones, in order:

| | Milestone | What it would cover |
|---|---|---|
| M0 | Research | captured in ADR 0001 (language) and the candidate records |
| M1 | Contract and core | versioned schema, generic adapter, deterministic diagnostics, no network |
| M2 | Bundle | packaging, checksums, signature, provenance, local distribution |
| M3 | P0 distribution | GitHub prerelease and Terraform/OpenTofu filesystem mirror |
| M4 | P1 | static HTTPS network mirror |

Decided along the way, and recorded in
[ADR 0001](adr/0001-implementation-language.md): Python 3.12, standard library
first, no third-party runtime dependency for the core.

What exists today instead of the CLI:

- `schemas/integration-v1.schema.json` — the manifest contract.
- `scripts/check_scaffold.py` — validates every candidate manifest, verifies
  present hashes, and fails closed if a candidate drops its signature or rights
  disclosure.
- `policies/default.json` — the publication gates.
- `docs/PUBLISHING.md` — the manual runbook that a CLI would eventually automate.

## Not planned

- Selecting PRs, resolving conflicts, or modifying upstream.
- Claiming upstream release authority or official status.
- Feeds, databases, services, or anything that must run to keep a candidate
  readable.
