# OpenUI — shadow candidate 0.21.0-shadow.4ed2f5b

An unofficial integration snapshot cut on 2026-12-27 from 30 open pull
requests applied in order to `thesysdev/openui` `main` at
`5b9dc3dbfb762894a98d3fa5a59c6c1405cf5070`, built and tested as one tree.
See [the shadow candidate definition](../../../docs/SHADOW-CANDIDATE.md) for
what this is and what it may claim.

**Tier 2 (evidence + npm package tarballs).** This candidate records the
manifest, source archive, build-input patch and measured results; attached to
the [release](https://github.com/synergiator/shadow-candidates/releases/tag/thesysdev-openui/0.21.0-shadow.4ed2f5b)
are 15 shadow-versioned npm package tarballs (`@openuidev/*`), the source
archive, the manifest/README/evidence copies and the SSH-signed checksum
inventory. Read the limitations before relying on a tarball: the inventory is
SSH-signed, the tarballs are not signed by upstream, and redistribution rights
for 28 third-party PRs are **unverified**.

## What was integrated

Upstream: `thesysdev/openui` at base `5b9dc3dbfb762894a98d3fa5a59c6c1405cf5070`
Integration commit: `4ed2f5bf797aecc968c52e09f611cc5f7dd4215d` (tree `01a5c93320bbdc91697916d931c0a7f082fc0b0e`)
Diff against the base: 301 files changed, 37,923 insertions(+), 9,457 deletions(-)

The 30 PR heads in the snapshot, in merge order:

| PR | Theme | Author |
|---|---|---|
| #594 | feat: render streaming reasoning content | Shinyaigeek |
| #614 | Add native Kotlin integration | amankoli09 |
| #687 | chore: pin Node.js to v24 (LTS) | Shinyaigeek |
| #710 | fix(#701): persist thread messages before switching to new chat | shogun444 |
| #759 | feat(react-ui): allow rich content components in StepsItem details | Shinyaigeek |
| #814 | fix(react-ui): align conversation starters with composer | pr3khar |
| #1088 | Keep model labels inside the plot, not out in the axis gutter | rahuldoval |
| #1124 | docs: add migration guide from json-render (Fixes #354) | SparshMishra09 |
| #1251 | fix(react-ui): stop voice-typing echo and duplication in composers | shogun444 |
| #1299 | lang-core: faster field access inside @Each | Aditya-thesys |
| #1335 | docs: use antialiased font smoothing on website and docs | devin-ai-integration[bot] |
| #1392 | feat(cli): allow --example repo:<owner>/<repo> from any GitHub repository | devin-ai-integration[bot] |
| #1451 | docs: track URLs that must keep working, and redirect the remaining 404s | zahlekhan |
| #1548 | ci: label and triage issues and pull requests | devin-ai-integration[bot] |
| #1576 | fix(a2ui): reject prototype-chain keys and out-of-range indexes in JSON Pointer updates | devin-ai-integration[bot] |
| #1577 | fix: route @OpenUrl actions through the safeOpenUrl scheme check | devin-ai-integration[bot] |
| #1661 | docs: add guide pages for integrations that had none | vishxrad |
| #1670 | feat(examples): add Slack bot example for @openuidev/channels | abhithesys |
| #1764 | feat(examples): illustration-assistant cookbook — model-directed images as typed nodes in a composed answer | synergiator |
| #1779 | fix(react-ui)!: put required props first in OverviewCardItem and ImageText | i-subham23 |
| #1780 | fix(lang-core): decode double-quoted escapes directly, so raw newlines/tabs no longer disable them | synergiator |
| #1845 | fix(angular-lang): retry a failed element on the next response | ankit-thesys |
| #1873 | docs: add OpenUI Live Replies to the community projects on Demos | MuhammadAhsan-Careem |
| #1900 | fix(react-lang, react-ui): submit the default values form inputs show | azelcs |
| #2063 | chore: update OpenUI templates and examples | thesys-pr-creator[bot] |
| #2067 | docs(examples): use a paid model in the Pi coding agent example | ritvik-thesys |
| #2070 | Announce Burn the Chat winners on the OpenUI homepage | rahuldoval |
| #2079 | feat(dashboard-library): no refresh interval on queries whose data doesn't change | AbhinRustagi |
| #2083 | fix(intelligent-ui): keep page choices and omit hidden gift notes from form submissions | i-subham23 |
| #2103 | feat(cli): create projects without GitHub or git, and fix sign-in and Ctrl+C reporting | AbhinRustagi |

Author breakdown (19 distinct identities): `synergiator` 2 (`#1764`, `#1780`);
`devin-ai-integration[bot]` 5; `Shinyaigeek` 3; `AbhinRustagi`,
`i-subham23`, `rahuldoval`, `shogun444` 2 each; `thesys-pr-creator[bot]` 1;
and 11 other authors 1 each (`Aditya-thesys`, `MuhammadAhsan-Careem`,
`SparshMishra09`, `abhithesys`, `amankoli09`, `ankit-thesys`, `azelcs`,
`pr3khar`, `ritvik-thesys`, `vishxrad`, `zahlekhan`).

Eight PRs from the wider queue were excluded by the RC snapshot because they
conflicted on `pnpm-lock.yaml` (`#642`, `#684`, `#685`, `#933`, `#1289`,
`#1578`, `#1759`) or on `.changeset/cli-browser-signin.md` with `#2103`
(`#2078`). Three other non-draft PRs (`#1760`, `#1765`, `#1778`) carried only
the `check` status and no `build` check-run. This candidate does not claim to
contain every open PR.

## Build inputs and versioning

The RC commit is the integration tree. To make a set of installable shadow
tarballs without publishing to npm, the candidate applies
`sources/openui-shadow-build-inputs.patch` (50 files, 37,874 bytes, sha256
`079fdde07b3368cc59f248c55e95d2cf19a4b663d8c5c136b10f6cfc3238ff6a`):
changeset pre-mode versioning (`.changeset/pre.json` tag `shadow.4ed2f5b` and
15 shadow-versioned public package manifests/changelogs), OR-range peer-window
patches for `a2ui`, `assistant-ui` and `react-ui`, and the regenerated
`pnpm-lock.yaml`. The patched lockfile is also stored as
`sources/pnpm-lock.shadow.yaml`, sha256
`138e810656f81548aeef51586385af9cf1f7d3b800f1e06a5a1334aa02386ffa`.

`build.config_digest` is the SHA-256 of the concatenation, in this order, of
`.node-version`, `package.json`, `pnpm-workspace.yaml`, the patched
`pnpm-lock.yaml`, and `sources/openui-shadow-build-inputs.patch`:
`eee45c67e3fd76d6d9797778c9ab5f584d5a601cc25d5f985a986219725dba91`.
`build.provenance` in the manifest records the build-input patch path, size and
sha256; `build.dependency_evidence` records `sources/pnpm-lock.shadow.yaml`.

Shadow-versioned public packages packed for this release (15):

| Package | Shadow version |
|---|---|
| `@openuidev/a2ui` | `0.5.1-shadow.4ed2f5b.0` |
| `@openuidev/angular-lang` | `1.3.3-shadow.4ed2f5b.0` |
| `@openuidev/assistant-ui` | `0.2.3-shadow.4ed2f5b.0` |
| `@openuidev/browser-bundle` | `0.2.5-shadow.4ed2f5b.0` |
| `@openuidev/channels` | `0.3.1-shadow.4ed2f5b.0` |
| `@openuidev/cli` | `0.6.7-shadow.4ed2f5b.0` |
| `@openuidev/dashboard-library` | `1.2.2-shadow.4ed2f5b.0` |
| `@openuidev/intelligent-ui-library` | `0.0.8-shadow.4ed2f5b.0` |
| `@openuidev/lang-core` | `1.4.3-shadow.4ed2f5b.0` |
| `@openuidev/react-headless` | `0.21.0-shadow.4ed2f5b.0` |
| `@openuidev/react-lang` | `1.4.3-shadow.4ed2f5b.0` |
| `@openuidev/react-ui` | `0.21.0-shadow.4ed2f5b.0` |
| `@openuidev/server` | `0.9.5-shadow.4ed2f5b.0` |
| `@openuidev/svelte-lang` | `1.3.3-shadow.4ed2f5b.0` |
| `@openuidev/vue-lang` | `1.3.3-shadow.4ed2f5b.0` |

Six other public packages remain at their stable versions and are not
included as release tarballs: `@openuidev/devtools@0.3.2`,
`@openuidev/langchain@0.0.3`, `@openuidev/observability@0.0.4`,
`@openuidev/observability-cloud@0.0.3`, `@openuidev/react-components@0.0.9`,
`@openuidev/react-email@0.4.0`. Each published tarball includes `LICENSE`;
no `NOTICE` file exists at the integrated revision (root license is MIT).

## What was verified

Run in the Node 24 / pnpm 10.33.0 container from the **published source
archive plus build-input patch** (not the authoring worktree):

```text
pnpm install --frozen-lockfile --store-dir /workspace/.pnpm-store   exit 0
pnpm run build:packages                                                exit 0
pnpm --filter "./packages/**" --workspace-concurrency=1 run ci         exit 0
pnpm --filter <shadow package> pack --pack-destination /out            15 tarballs
```

Package CI ran 20 `ci` scripts (the 21st public package,
`@openuidev/react-components`, has no `ci` script). Across them, 1,880 tests
passed and 8 were skipped; the skips are pre-existing `it.skip` cases in
`packages/react-ui/src/cloud/CloudArtifact/__tests__/SourcesPopover.test.tsx`
that are also skipped at base `5b9dc3d`. Some `ci` scripts only run lint/format
and have no test step; see `ACCEPTANCE-EVIDENCE.md`.

Installing all 15 tarballs together with npm succeeded in the Node 24 container
and on the Node 22 host (`added 412 packages`, no `ERESOLVE`). The install does
pull stable npm dependencies and nests stable duplicates under
`@openuidev/devtools@0.3.2`; read the limitations.

## What was not verified

- **No signature on the tarballs.** The `SHA256SUMS` inventory is signed with
  the publisher's release key (`SHA256SUMS.sig`,
  `SHA256SUMS.allowed_signers`), but the tarballs carry no upstream or
  publisher signature.
- **No npm registry publication.** Nothing is pushed to npm; these tarballs
  are GitHub prerelease assets only.
- **Rights unverified.** 28 of 30 PRs are third-party open contributions;
  see the manifest limitations.
- **No end-to-end or consumer acceptance run.** No browser, Playwright, Python
  (`uv`) or Kotlin/Swift tests. `packages/py-server` and native Kotlin/Swift
  packages were not built or published.
- **Package checker incompatibility.** `scripts/verify-peer-windows.mjs` in
  the upstream tree does not parse the OR-style peer ranges added by the
  shadow patch (`unsupported comparator "||"`), so `pnpm run release:publish`
  was not used.
- **Tarball bytes are not fully reproducible.** Re-packing produced identical
  files and semantically equal `package.json` but different tarball hashes for
  `assistant-ui` and `react-lang` due to dependency key ordering.

## Reproduce it

The source archive is reproducible from a clone of the RC commit:

```sh
git archive --format=tar.gz -o source.tar.gz 4ed2f5bf797aecc968c52e09f611cc5f7dd4215d -- . ':(exclude)docs/public'
sha256sum source.tar.gz
# expect 26af8878a28ec80c6ccb34905043e3a41fcc7224769df50ac8a17dd1527a21ae
```

Then extract the archive, apply `sources/openui-shadow-build-inputs.patch`,
install with pnpm 10.33.0 on Node 24, run the three gates above, and pack the
15 shadow-versioned public packages. The full RC tree is commit `4ed2f5bf797aecc968c52e09f611cc5f7dd4215d` on
branch `rc/openui-20261227-5b9dc3db` of the `synergiator/openui` fork.

## Report a defect

Include the candidate version, the failing command or test, and whether it also
fails on base `5b9dc3d`. That last point separates an integrated defect from a
pre-existing one.

## Upstream status

This snapshot is dated 2026-12-27. No upstream issue or pull request was posted
from this candidate; this candidate implies no upstream endorsement or release
authority. The evidence applies to the head SHAs recorded in the manifest, not
to the current heads if they have moved since the cut.

## Status

| | |
|---|---|
| Tier | 2 (evidence + npm package tarballs) |
| Signature | inventory SSH-signed (`SHA256SUMS.sig`); 15 tarballs unsigned by upstream |
| Rights | `unverified` — 28 of 30 PRs are third-party contributions |
| Build/unit | package build exit 0; package CI 20/20 `ci` scripts exit 0 (1,880 pass, 8 pre-existing skips) |
| Acceptance | npm install smoke test of all 15 tarballs exit 0; no end-to-end consumer run |
| Upstream authority | none; this is not a thesysdev/OpenUI release or release candidate |
