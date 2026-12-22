# ADR 0001 — Implementation language for the publisher CLI

- Status: accepted
- Date: 2026-12-20
- Deciders: repository owner
- Supersedes: the open language question from the M0 research phase

## Context

`AGENTS.md` requires M0 to choose a language and toolchain before M1 core work.
The repository currently ships no implementation: the only executable code is
`scripts/check_scaffold.py`, a standard-library-only validator for manifests and
candidate fixtures.

What the deferred CLI must eventually do (see [ROADMAP.md](../ROADMAP.md)):

- validate JSON against a versioned schema
- walk an input tree safely (reject traversal, symlinks, duplicates, unsafe archives)
- hash files deterministically and compute a canonical identity
- read and write a small amount of local JSON state
- call a distribution API (GitHub releases) over HTTPS
- shell out to a signer (GPG or Sigstore) in a trusted, separate step

It must not run a service, hold a database, or execute anything from a manifest.

## Decision

**Python 3.12, standard library first, no third-party runtime dependency for the
core.** Add dependencies only when a specific gate needs one, and pin them.

CLI shape: a `python -m snapshot_publisher` module with a `pyproject.toml`
`[project.scripts]` entry point. Distribution: `pipx`/`uv` install from the repo,
not a published package, until M3.

## Options considered

| Option | Fit | Why not chosen |
|---|---|---|
| **Python 3.12, stdlib-first** | validates JSON, hashes, walks paths, and speaks HTTPS with no dependency | — chosen |
| Go | single static binary, strong stdlib, matches the provider under test | the tooling here is short-lived glue; a Go toolchain and build matrix add cost for no gate gained, and reviewers of a *publishing* tool benefit from reading the policy logic without compiling it |
| Rust | strongest archive-safety and type guarantees | highest authoring cost for a small CLI; the safety the gates need is policy checks, not memory safety |
| Node/TypeScript | good HTTPS and JSON story | adds a runtime and a lockfile ecosystem for logic that is fundamentally file hashing and policy evaluation |

## Consequences

- The validator already proves the stdlib path works: schema subset checking,
  hashing, and fail-closed policy assertions in one file with no dependencies.
- JSON Schema validation beyond the implemented subset will need a library
  (`jsonschema`) or continued careful subset growth. Choosing a library is a
  per-milestone decision, not a blank cheque.
- Archive handling (M1 negative tests: traversal, symlinks, zip bombs) is the one
  place where a dependency may earn its place. Evaluate `zipfile` from stdlib
  first; it exposes member names and sizes, which is what the gate needs.
- No compiled artefact means the tool cannot be handed to a consumer as a single
  binary. That is acceptable while the primary distribution of a *candidate* is
  data plus a documented command, not the publisher itself.

## Notes

This ADR resolves the M0 language question. It does not claim the CLI is
implemented; the milestone rows in [ROADMAP.md](../ROADMAP.md) remain unmet.
