# Shadow candidates

Unofficial integration snapshots of open upstream pull requests, published so a
combination can be tried before it is merged. Each candidate records what was
integrated, what was measured, and what is not known.

**Independent.** No candidate is an upstream release, an upstream release
candidate, or endorsed by the project it integrates. There is no upstream release
authority here.

**Boundary:** work starts from a chosen PR set and an integration commit. This
repository does not select PRs, resolve conflicts, modify upstream, or claim any
release authority over the upstream project.

## Candidates

| Project | Candidate | Tier | Status |
|---|---|---|---|
| [apache/cloudstack-terraform-provider](candidates/apache-cloudstack-terraform-provider/0.7.0-shadow.224ce17/README.md) | `0.7.0-shadow.224ce17` | 2 | 8 PRs integrated; 6/6 simulator tests, 4/8 PRs also verified on a real backend |
| [thesysdev/openui](candidates/thesysdev-openui/0.21.0-shadow.4ed2f5b/README.md) | `0.21.0-shadow.4ed2f5b` | 2 | 30 PRs integrated; 15 shadow-versioned npm tarballs; package build and package CI exit 0; npm install smoke test exit 0 |

Each candidate lives at `candidates/<owner>-<repo>/<candidate-id>/`. Its manifest
records the exact commits, hashes and test results; the built archives are
attached to the matching GitHub release under the namespaced tag
`<owner>-<repo>/<candidate-id>`.

## Reading order

1. [docs/SHADOW-CANDIDATE.md](docs/SHADOW-CANDIDATE.md) — what a candidate is, the two tiers, and the version-naming rules Terraform and OpenTofu enforce.
2. [docs/PUBLICATION.md](docs/PUBLICATION.md) — what a bundle contains and which gates apply before publication.
3. [docs/PUBLISHING.md](docs/PUBLISHING.md) — the runbook: sign the inventory, publish, verify as a consumer.
4. [docs/TIER2-GATES.md](docs/TIER2-GATES.md) — why a binary candidate may be published with the rights gate open, and how that gate is discharged.
5. [docs/ROADMAP.md](docs/ROADMAP.md) — what is deliberately not built yet.
6. [AGENTS.md](AGENTS.md) — operating rules for agents working in this repository.

```sh
make check   # validate every candidate manifest and verify present hashes
```

## License

Apache License 2.0 (see [LICENSE](LICENSE)). It covers this repository's own
content: it grants no rights to any upstream project's code, marks, or unmerged
contributions. Those are assessed per integration, and the rights status of each
candidate is recorded in its manifest.
