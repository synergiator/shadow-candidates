# CloudStack Terraform Provider — shadow candidate 0.7.0-shadow.224ce17

An unofficial integration snapshot cut on 2026-12-18 at `bcd7ac3`: eight pull
requests open at that date applied to upstream `main`, built and tested as one
tree. See
[the shadow candidate definition](../../../docs/SHADOW-CANDIDATE.md) for what this
is and what it may claim.

**Tier 2 (evidence + binaries).** This candidate carries the manifest, the
source archive, the measured test results, and — attached to the
[release](https://github.com/synergiator/shadow-candidates/releases/tag/apache-cloudstack-terraform-provider/0.7.0-shadow.224ce17)
— the built archives for three platforms. Read the limitations before relying on
an archive: the checksum inventory is SSH-signed, the archives are not, and
redistribution rights for two third-party contributions are **unverified**.

## What was integrated

Upstream: `apache/cloudstack-terraform-provider` at base `bcd7ac3`
Integration commit: `224ce17` (tree `3a469fd1`)

| PR | Theme | Author |
|---|---|---|
| #218 | egress firewall all-ports (fixes #202) | sidshas03 |
| #364 | quota PreCheck nil-Meta panic | synergiator |
| #367 | pod/cluster import + computed attrs | synergiator |
| #369 | `cloudstack_ipaddress` project scoping | synergiator |
| #371 | `ssh_keypair` + `volume` project scoping | synergiator |
| #372 | `cloudstack_template` project scoping | synergiator |
| #323 | VM scaling via `ScaleVirtualMachine` | sureshanaparti |
| #375 | template `size` population | synergiator |

Eight PRs, seven distinct: `#375` is subsumed by `#372`, which carries it as a
prerequisite. Diff against the base: 26 files, +1557 / −204.

## What was verified

Run on amd64 real hardware, CloudStack simulator 4.22.0.0, OpenTofu 1.13.10,
Go 1.23.0:

```
gofmt    clean
go vet   exit 0
go build exit 0
go test ./...              ok  cloudstack  0.082s

--- PASS: TestAccCloudStackInstance_scale         (33.21s)
--- PASS: TestAccIPAddressDataSource_project        (5.39s)
--- PASS: TestAccSshKeyPairDataSource_project       (1.43s)
--- PASS: TestAccVolumeDataSource_project           (2.63s)
--- PASS: TestAccCloudStackCluster_import           (5.90s)
--- PASS: TestAccCloudStackPod_import               (5.83s)
```

The packed filesystem mirror path was verified separately on OpenTofu 1.13.11
linux_arm64: the `linux_arm64` archive, renamed to the SemVer version
`0.7.0-shadow.224ce17`, resolves from a local mirror and records a stable `h1:`
lock hash.

## What was not verified

- **No signature.** No GPG secret key exists in the build environment, and
  goreleaser's sign step requires one. Every archive is unsigned.
- **No consumer run.** The acceptance results above come from the RC worktree, not
  from a candidate installed by a third party.
- **arm64 acceptance impossible here.** The simulator image is amd64-only and
  SIGSEGVs under emulation. arm64 is compile-verified only.
- **12 of 15 platforms were built but not retained.** They were hashed into
  `SHA256SUMS-all-15-targets.txt` upstream of this candidate. Do not describe them
  as available.
- **Rights unverified.** Two of the eight PRs are third-party unmerged
  contributions.

## Reproduce it

```sh
git clone https://github.com/apache/cloudstack-terraform-provider
cd cloudstack-terraform-provider
git checkout bcd7ac3
# apply the eight PR heads in the order listed in integration.json
# build with the pinned inputs recorded in build.config_digest
```

The source archive here is reproducible from a clone containing the integration
commit:

```sh
git archive --format=tar.gz -o source.tar.gz 224ce17
sha256sum source.tar.gz   # expect 78ba8be3cc65391ed68798ddb452532e523b4a00de6ced0c99ce3b584addcf6d
```

## Report a defect

Include the candidate version, the failing command or test, and whether it also
fails on base `bcd7ac3`. That last point is what separates an integrated defect
from a pre-existing one.

## Upstream status

What is open, merged or blocked upstream is tracked in
[cloudstack-terraform-provider#366](https://github.com/apache/cloudstack-terraform-provider/issues/366).
This snapshot is dated 2026-12-18. Since the cut: #364 and #367 merged on
2026-12-21, #375 was closed and folded into #372, and the heads of #218, #323,
#371 and #372 have moved; #377 is not in this snapshot. The evidence here applies
to the head SHAs recorded in the manifest, not to the current heads.

## Status

| | |
|---|---|
| Tier | 2 (evidence + binaries) |
| Signature | inventory SSH-signed (`SHA256SUMS.sig`); archives unsigned by upstream |
| Rights | `unverified` — `#218`/`#323` are third-party unmerged contributions |
| Acceptance | 6/6 simulator; 4 of 8 PRs also verified against a real backend (zvci) |
| Upstream authority | none; this is not an ASF release or release candidate |
