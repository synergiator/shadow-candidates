# Agent instructions

## Mission

Publish shadow release candidates: unofficial integrations of open upstream pull
requests, with the evidence that lets someone decide whether to try them. Work
exclusively in this repository. Do not extend or modify RCO or any upstream
project, select PRs, resolve conflicts, or claim upstream release authority.

## How a candidate is made

1. Pick an upstream project and an integration commit; record the upstream
   repository, base commit and the exact PR heads.
2. Place it at `candidates/<owner>-<repo>/<candidate-id>/` with `integration.json`,
   `README.md`, `ACCEPTANCE-EVIDENCE.md` and (when the source can be preserved)
   `sources/`.
3. Run the checker: `make check`.
4. Tag `<owner>-<repo>/<candidate-id>` and publish a prerelease carrying the
   archives, the inventory and its signature. Follow `docs/PUBLISHING.md`.

## Rules

- Record what was measured and what was not. Never describe an unverified
  platform, PR or backend as verified.
- A candidate must state its rights status and its signature status in its
  manifest. A release must not hide either.
- Publish prereleases, never latest. No candidate is an upstream release.
- Namespaced tags only: `<owner>-<repo>/<candidate-id>`. A bare version tag would
  collide across projects.
- The checksum inventory lists published assets and nothing else. Sign it with
  the release key; verify it as an anonymous consumer before calling it published.
- Keep this repository's license separate from upstream rights. Apache-2.0 here
  grants nothing over upstream code or unmerged contributions.
- Do not put a personal or work email in published artefacts. Commit and sign as
  `synergiator <1834666+synergiator@users.noreply.github.com>`.

## Boundaries

- No PR selection, no conflict resolution, no modification of upstream.
- No claim of official approval, production readiness, or reproducible binaries
  without evidence.
- Do not use production CloudStack for tests.
