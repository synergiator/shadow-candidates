# Packaging, policy, security and operations

## Bundle
```
snapshot/
  sources/ binaries/
  manifest.json provenance.json test-report.json RELEASE_NOTES.md
  LICENSE NOTICE THIRD_PARTY_NOTICES
  sbom.spdx.json SHA256SUMS SHA256SUMS.sig
```
Include applicable verified license/notice files (do not fabricate empty notices). SPDX or CycloneDX SBOM; record generator/version and coverage. Sign full checksum inventory (exclude self/signature to avoid recursion); verification uses an independently trusted expected signer, not a key supplied by the bundle. Include source-to-artifact linkage and original build provenance when available; distinguish producer claims, publisher observations and publisher attestation (the latter cannot attest to a build it did not perform). Include test results, skips, limitations, exact source and PR SHAs, build config, known compatibility concerns and independent/unofficial status.

## Gates
Default policy template: policies/default.json. Block publication on missing provenance/rights/license evidence, bad hashes, failed build or failed/not-run required tests, untrusted or missing signatures, unresolved destination ownership, conflicting version/digest, misrepresentation. Permit skipped non-required acceptance only under explicit experimental policy and disclosure. Missing optional platforms may be disclosed; never label missing binaries as supported. Verify rights to unmerged contributions, notices and third-party material against actual integrated tree. Do not imply ASF endorsement or upstream maintainership. No official release candidates.

## Distribution
P0: local immutable output, GitHub prerelease, local Terraform mirror. P1: static HTTPS network mirror. P2: OCI and independent registry namespaces.
GitHub: publisher-controlled repo allowlisted by owner/name and verified identity; deny both upstream source and release repos. Generate distinct versions and tags; use draft/staging to verify complete asset set before publication. Mark prerelease, not latest stable. Check existing release and asset digests; same exact verified bundle is no-op, different content blocked. Handle concurrent attempts and partial failure explicitly; no blind overwrites. Verify after upload, record publication receipt, URL, digests and signer. Never run upstream GoReleaser publish settings.

## Security / operations
- Isolate untrusted build/testing with no publish or signing credentials and no production network access. Trusted pipeline takes verified artifacts only; avoid executing their contents.
- Enforce size limits, safe paths and archive member types (no traversal, device files, hardlinks, unsafe symlinks, decompression bombs). Protect against path swaps between verification and publication.
- Least privilege and scoped short-lived credentials; pin dependencies/actions, log redacted diagnostics. Sign using anchored trust roots and verify offline where possible.
- Separate local packaging from privileged publication. Never auto-publish; authorization bound to destination, version and digest.
- Use immutable versions and explicit storage retention. In compromise, document withdrawal/revocation, affected versions/digests, public warning and consumer recovery; do not silently replace binaries. Preserve auditable incident record and verify deletion/withdrawal semantics of the target.
- Keep licensing and publisher identity distinct from upstream. Confirm before distributing externally.
