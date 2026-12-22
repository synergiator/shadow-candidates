# Shadow release candidates

A shadow release candidate is a **verified, pre-release permutation of unmerged
pull requests**, published so that people can try it, find defects, and build
merge confidence from precomputed evidence instead of waiting for reviewers to
serialise the work.

This document defines what a candidate is, what it may claim, and how it is
delivered. It sits downstream of RCO: RCO selects and verifies the permutation;
this repository packages and distributes the result.

## The problem it addresses

An upstream project with many concurrent PRs has a verification bottleneck. Each
PR is reviewed and tested alone, so nobody knows whether a given *combination*
works until it is merged. Reviewers therefore merge serially, and every merge
re-runs the risk that the next one breaks the tree.

RCO answers "which combination is largest and still green". That answer is only
useful if people can act on it: try the combination, reproduce the result, and
find the defects the combination contains. A shadow candidate is how the answer
travels.

## Two tiers

Candidates ship in two tiers, gated differently. Both are described by the same
manifest; the tier decides what may be distributed.

| | Tier 1 — evidence | Tier 2 — artifacts |
|---|---|---|
| Contents | manifest, source archive, build recipe, test evidence, hashes | Tier 1 plus the built archives |
| Consumer action | build it, or verify their own build against the recorded hashes | install and run directly |
| Rights position | distributes this project's observations about public commits | redistributes third-party binaries |
| Signature | not required to publish evidence | required |
| Available now | yes | **yes**, with the rights gate disclosed |

Tier 1 is publishable today because it distributes observations about public
commits and a source archive of an Apache-2.0 tree, not binaries carrying
unsettled third-party rights.

Tier 2 has two gates:

1. **Signature — met.** The checksum inventory is SSH-signed with the publisher's
   GitHub-registered key, and the release ships `SHA256SUMS.sig` plus
   `SHA256SUMS.allowed_signers` so anyone can verify with stock `ssh-keygen`. No
   GPG key exists in the build environment; SSH was chosen because a verified
   signing key was already registered. This signs the inventory, which binds the
   archives to a known publisher — it does not give the archives an upstream
   signature, because upstream has signed nothing.
2. **Rights — open, disclosed.** Six of the eight integrated PRs are authored by
   `synergiator`; `#218` (`sidshas03`) and `#323` (`sureshanaparti`) are
   third-party unmerged contributions. Redistribution rights are not established
   and there is no `NOTICE` at the integrated revision. The candidate publishes
   with `rights.status = "unverified"` stated in the manifest, the candidate
   README and the release body.

Publishing with gate 2 open is a deliberate, documented exception for this
candidate, not a policy change: nothing is published to any registry, the release
is prerelease and never latest, and both contributors are named on the release.
See [TIER2-GATES.md](TIER2-GATES.md) for the discharge paths. If a
contributor objects, the release is withdrawn and a 6-PR candidate is built
instead.

The rights gate stays open until one of those paths is taken.

## Honest boundary

A candidate is an **unofficial integration snapshot**. It is not an ASF release,
not an upstream release candidate, and implies no upstream endorsement or release
authority. Every manifest states this in `limitations`, and every published
description repeats it.

The word "shadow" exists to prevent the opposite reading: a candidate shadows a
release, it does not precede or replace one.

`docs/PUBLICATION.md` requires "no official release candidates". This document is
consistent with that rule: the prohibition is on presenting a candidate as an
officially sanctioned release candidate of the upstream project. A shadow
candidate is explicitly unofficial, is never labelled or tagged as an upstream
release candidate, and carries the disclaimer in every artifact it ships.

## Deterministic identity

A candidate is identified by content, not by a build timestamp or a branch name.
The identity inputs are:

- upstream repository and base commit
- the ordered list of PR numbers and their exact head commits
- the resulting integration commit and its tree
- the pinned build inputs (`.goreleaser.yml`, `go.mod`, `go.sum`)

Two candidates with the same identity inputs must produce the same manifest
identity. Rebuilding the same tree and getting the same source hash is verified
in practice: `git archive` on the RC tree is byte-identical across runs
(`78ba8be3…`, reproduced twice).

Artifacts are named by the version, not by the identity. The mapping between the
two lives in the manifest, because the artifact name cannot carry it: the provider
binary embeds no version or commit at all.

## Version naming

Terraform and OpenTofu parse provider versions as **strict SemVer**, and this
constrains the name in ways that are easy to get wrong. Measured on OpenTofu
1.13.11 against a packed filesystem mirror:

| version string | resolves |
|---|---|
| `0.7.0-shadow.224ce17` | yes |
| `0.7.0-snapshot` | yes |
| `0.7.0-rc.1` | yes |
| `0.7.0-alpha.1` | yes |
| `0.7.0-SNAPSHOT-224ce17` | **no** |
| `0.7.0-SNAPSHOT.224ce17` | **no** |
| `0.7.0-RC.1` | **no** |

Uppercase prerelease identifiers are not valid SemVer, and the tool reports only
`no available releases match the given constraints` — it does not say the version
string was rejected. Goreleaser's own `{{ .Version }}` for a snapshot build
produces `0.7.0-SNAPSHOT-<sha>`, which is exactly a name no client will accept.

The rule for this repository:

- version scheme is `<upstream-minor>.<...>-shadow.<short-sha>`, all lowercase
- the candidate never reuses or claims an upstream release version
- renaming an archive to a valid version **must not change its bytes**; verify
  with `sha256sum` before and after
- the original build name is recorded in `limitations` whenever it is not a valid
  version, so the reader can tell the rename from a rebuild

## Delivery

### Tier 1 — evidence bundle

```
candidates/<provider>/<version>/
  integration.json          # the manifest, schema-validated
  README.md                 # what it is, what was verified, what was not
  sources/                  # git archive of the integration commit
```

Published as files in this repository. Consumers verify with
`sha256sum -c`, and can reproduce the source archive with
`git archive --format=tar.gz -o … <commit>` from their own clone.

### Tier 2 — packed filesystem mirror

When Tier 2 opens, artifacts are laid out in the packed mirror structure that
Terraform and OpenTofu expect:

```
<mirror>/registry.terraform.io/cloudstack/cloudstack/
  terraform-provider-cloudstack_<version>_<os>_<arch>.zip
```

Two traps verified during this work, both of which fail with misleading errors:

- **Hostname.** The source address must be written in full as
  `registry.terraform.io/cloudstack/cloudstack`. With the short form
  `cloudstack/cloudstack`, OpenTofu resolves the provider at
  `registry.opentofu.org`, the mirror's `include` pattern never matches, and the
  failure looks like a missing release rather than a hostname mismatch.
- **Platform completeness.** A mirror holding only `linux_amd64` reports
  `Incompatible provider version` on an arm64 host. Every platform the candidate
  claims must be present, and the set of claimed platforms must match what was
  actually built.

A working client configuration:

```hcl
provider_installation {
  filesystem_mirror {
    path    = "/abs/path/to/verified/mirror"
    include = ["registry.terraform.io/cloudstack/cloudstack"]
  }
  direct {
    exclude = ["registry.terraform.io/cloudstack/cloudstack"]
  }
}
```

Initialising against this mirror produced a lock entry recording the archive's
`h1:` hash, and the recorded hash was stable across a clean re-init.

## The feedback loop

The point of trying a candidate is to find defects before merge. A consumer
report is useful only if it can be tied to a candidate, so every report should
carry:

- the candidate version
- the integration commit and its tree
- the failing test or command
- whether it fails on the base commit too

The last point separates an integrated defect from a pre-existing one, and it is
the question a reviewer will ask first.

A worked example of why this matters happened while this document was written.
PR `#323` was rebased upstream mid-session. The new head `914e3ea` splits a quoted
string across a line break inside a raw string in
`cloudstack/resource_cloudstack_instance_test.go`, so Terraform rejects the
configuration at parse time and the acceptance test fails in 0.11s. The defect
was invisible in review, passed every static check, and only surfaced by running
the integrated tree. The candidate records the repair commit and names the
inherited defect in `limitations`. That is the loop doing its job before anyone
downloaded anything.

## What a candidate must never do

- claim to be, or imply that it is, an upstream release or release candidate
- describe a platform as available when its archive was not retained
- reuse an upstream version number
- publish artifacts without a trusted signature and settled rights
- silently change the bytes of an artifact between manifest and mirror
- treat a producer's assertion as verified evidence

## First candidate

`candidates/apache-cloudstack-terraform-provider/0.7.0-shadow.224ce17/` is the first
real candidate:

| field | value |
|---|---|
| upstream | `apache/cloudstack-terraform-provider` @ `bcd7ac3` |
| integration | `224ce17` (tree `3a469fd1`) |
| PRs | `218, 364, 367, 369, 371, 372, 323, 375` (8, one subsumed) |
| diff vs base | 26 files, +1557 / −204 |
| platforms retained | `linux_amd64`, `linux_arm64`, `darwin_arm64` |
| platforms built, not retained | 12 |
| signature | inventory SSH-signed; archives unsigned |
| rights | unverified (disclosed) |
| tier | 2 |

It is Tier 2. The three archives are attached to the
[release](https://github.com/synergiator/shadow-candidates/releases/tag/apache-cloudstack-terraform-provider/0.7.0-shadow.224ce17),
with `SHA256SUMS`, `SHA256SUMS.sig` and `SHA256SUMS.allowed_signers`. The manifest
records the verified hashes, the measured acceptance results and eleven
limitations — including the 12 built-but-not-preserved targets, the missing
binary version identity, the unverified rights for two contributions, and the
four PRs that could not be exercised against a real backend.
