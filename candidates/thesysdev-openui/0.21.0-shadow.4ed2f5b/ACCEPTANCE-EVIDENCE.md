# Acceptance evidence — OpenUI shadow candidate `0.21.0-shadow.4ed2f5b`

This candidate is a Tier 2 package-tarball candidate built from the OpenUI
30-PR integration commit `4ed2f5bf797aecc968c52e09f611cc5f7dd4215d` (tree
`01a5c93320bbdc91697916d931c0a7f082fc0b0e`) on base
`5b9dc3dbfb762894a98d3fa5a59c6c1405cf5070`.

## What was measured

All commands below were run in a `linux/arm64` Debian 12 bookworm container
with Node `v24.24.0`, npm `11.21.3`, pnpm `10.33.0` (`openui-shadow-node24:local`,
image id `sha256:f759223bcf02750e7d569c5bad1d6c9f991e1f85feb7efcd9981f07ad32ee01a`).

The published source archive (`sources/openui-rc30-source.tar.gz`, sha256
`26af8878a28ec80c6ccb34905043e3a41fcc7224769df50ac8a17dd1527a21ae`) was
extracted, then `sources/openui-shadow-build-inputs.patch`
(sha256 `079fdde07b3368cc59f248c55e95d2cf19a4b663d8c5c136b10f6cfc3238ff6a`)
was applied. The following gates were then run from that extracted tree:

| Gate | Command | Result |
|---|---|---|
| Install | `pnpm install --frozen-lockfile --store-dir /workspace/.pnpm-store` | exit 0 |
| Build | `pnpm run build:packages` | exit 0 |
| Package CI | `pnpm --filter "./packages/**" --workspace-concurrency=1 run ci` | exit 0 |
| Pack | `pnpm --filter <shadow package> pack --pack-destination /out` | 15 tarballs written |

Package CI ran the `ci` script of 20 of the 21 public packages. The remaining
public package, `@openuidev/react-components@0.0.9`, has no `ci` script in its
manifest (it has `build`, `typecheck` and `lint:check` only). Summed over the
`ci` output, 1,880 tests passed and 8 were skipped; the 8 skips are pre-existing
`it.skip` cases in `packages/react-ui/src/cloud/CloudArtifact/__tests__/SourcesPopover.test.tsx`
and are also skipped at base `5b9dc3d`. Several packages' `ci` scripts only run
lint and format checks (for example `@openuidev/cli`, `@openuidev/a2ui`,
`@openuidev/react-headless`, `@openuidev/devtools`, `@openuidev/browser-bundle`);
their `ci` pass is not a test-suite pass.

## Install smoke test

All 15 published tarballs were installed together into an empty npm project:

```sh
mkdir /app && cd /app
npm init -y
npm install /pkgs/*.tgz --no-audit --no-fund
```

- Node 24 container (`npm 11.21.3`): exit 0, `added 412 packages`, no `ERESOLVE`.
- Host Node `v22.22.1` (`npm 10.9.4`): exit 0, `added 412 packages`, no `ERESOLVE`,
  with `EBADENGINE` warnings for Angular packages requiring Node `^22.22.3`,
  `^24.15.0` or `>=26.0.0`.

Top-level installed shadow packages were the 15 published ones. Transitive
resolution also pulled stable `@openuidev/observability@0.0.4` and
`@openuidev/react-components@0.0.9` from npm, and npm nested stable
`@openuidev/react-lang@1.4.2` and `@openuidev/lang-core@1.4.2` under
`@openuidev/devtools@0.3.2` because that unchanged stable package declares an
optional peer `@openuidev/react-lang >=1.0.0 <2.0.0` without a prerelease
allowance. See the manifest limitations.

## Not run

- No end-to-end, browser, Playwright, Python (`uv`) or Kotlin/Swift tests.
- No consumer project build against the installed tarballs.
- `pnpm run release:publish` was not run: its first step,
  `scripts/verify-peer-windows.mjs`, throws `unsupported comparator "||"` on
  the OR-style peer windows added in `sources/openui-shadow-build-inputs.patch`.
- `node scripts/sync-python-version.mjs --check` was not run successfully; it
  rejects the shadow Python version string.
- `packages/py-server` (`openui-server`) and the native Kotlin/Swift packages
  were not built, tested or published.
