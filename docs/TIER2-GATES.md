# Tier 2 gates

Tier 2 is binary distribution. It has two gates. One is now met; the other is
still open and is **disclosed on the published release rather than silently
waived**.

Status as of 2026-12-21:

| Gate | State |
|---|---|
| Trusted signature | **met** — SSH signing, key registered on GitHub |
| Redistribution rights | **open** — disclosed, not discharged |

The decision to publish with an open rights gate was taken deliberately. What
follows records what was decided, why, and what remains.

## Gate 1 — trusted signature (met)

| | |
|---|---|
| Policy | `policies/default.json` → `public_requires_trusted_signature` |
| State | met |
| Scheme | SSH signature (`ssh-keygen -Y sign`), Ed25519 |
| Key | `synergiator release signing (shadow-candidates)`, GitHub key id 1453167, fingerprint `SHA256:wNWciOZybtYluoNfalL8/zhqxlm/Ru6mYPvC30e59RM` |
| Principal | `1834666+synergiator@users.noreply.github.com` |
| Scope | signing only — the key cannot authenticate to GitHub (`ssh -F /dev/null … → Permission denied (publickey)`) |
| Published | `SHA256SUMS`, `SHA256SUMS.sig`, `SHA256SUMS.allowed_signers` on each release; the release tag is signed too (`git tag -s`, GitHub `verified: true`) |
| Verify | `ssh-keygen -Y verify -f SHA256SUMS.allowed_signers -I 1834666+synergiator@users.noreply.github.com -n file -s SHA256SUMS.sig < SHA256SUMS` |

Why SSH rather than GPG: no GPG secret key exists on the build host, and
`goreleaser`'s sign step requires `GPG_FINGERPRINT`. SSH signing verifies with
stock `ssh-keygen`. The trade-off accepted: GPG-oriented consumers must use
`ssh-keygen` or convert. The fingerprint and `allowed_signers` file are
published so verification needs nothing from us.

The signing key is dedicated to this purpose and separate from git
authentication. `synergiator` pushes with `~/.ssh/my-github-com_ecdsa` (declared
in `~/.ssh/config`); the release key is registered on GitHub **only** as an SSH
signing key, so it cannot be used to push even if it leaks. An earlier revision
of this release signed with the house key `synergiator signing (spark,
ed25519)` and asserted a work-email principal on a personal account;
both were corrected in the re-signed release.

This signs the **checksum inventory**, not the archives. Anyone can confirm the
inventory came from the publisher and that the archives match it. It says
nothing about the archives' upstream provenance — see Gate 2 and the
per-candidate limitations.

## Gate 2 — redistribution rights (open, disclosed)

| | |
|---|---|
| Policy | `policies/default.json` → `public_requires_verified_redistribution_rights` |
| State | **open** |
| Owner | repository owner (`synergiator`) |
| Observed | of the 8 integrated PRs, 6 are authored by `synergiator`; `#218` is authored by `sidshas03` and `#323` by `sureshanaparti`. Both are **unmerged** contributions. There is **no `NOTICE` file** at the integrated revision; `LICENSE` is Apache-2.0. |
| Effect | the archives contain two other people's unmerged work. Apache-2.0 on the repository does not by itself answer whether a third party may redistribute a build that includes those contributions. |

### The decision

Binaries are published with `rights.status = "unverified"` in the manifest and
the limitation stated on the release page. The alternative — withholding the
archives — was rejected because the archives are the only way most people can
try a candidate, and their absence did not remove the rights question; it only
moved the build into each consumer's environment, where the same unmerged
contributions are still being compiled.

What makes publication acceptable rather than reckless:

- nothing is published to any registry, so no version can be pulled transitively
  by someone who did not choose it;
- the release is marked prerelease and never latest;
- the manifest and the release body both state the rights status and name the
  two contributors;
- the artefacts are unsigned upstream and carry no version identity, so nobody
  can mistake them for an official build.

### Discharge, in order of preference

1. **Both PRs merge upstream** — the integrated tree becomes an ordinary upstream
   revision and the question disappears. Depends on others.
2. **Written permission from both authors** for redistribution of the
   integration. Depends on others.
3. **Drop `#218` and `#323`**, re-verify, ship a 6-PR candidate whose content is
   entirely ours. The only path fully in our control; costs a rebuild plus the
   acceptance suite.

Until one of these lands, the gate stays open and stays disclosed. If a
contributor objects, the release is withdrawn and path 3 is taken.

## What this document does not claim

Publishing under a disclosed open gate is a decision, not a pass. `policies/
default.json` still records the gate as required; the release is an explicit,
documented exception for this candidate, not a change to the policy. Changing
the policy itself would be a separate decision with its own record.
