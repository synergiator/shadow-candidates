# Publishing a shadow candidate

The runbook for taking a verified candidate from the repository to a signed
public release, and for verifying it the way a consumer would. Every trap in
this file was measured on a real run, not anticipated.

## 1. Prepare the inventory

The checksum inventory lists **exactly the assets that will be published**, and
nothing else. Generate it in the directory that holds the release assets:

```sh
sha256sum *.zip *.tar.gz *.json *.md > SHA256SUMS
```

Do **not** include the release body file. A body file that leaks into the
inventory makes `sha256sum -c` fail for every consumer — it did once, and was
caught only by downloading the release and checking it.

Check the three binaries against the manifest before hashing:

```sh
python3 - <<'PY'
import hashlib, json, os
m = json.load(open("snapshot-publisher-<candidate>.integration.json"))
for a in m["artifacts"]:
    f = os.path.basename(a["path"])
    print("OK" if hashlib.sha256(open(f, "rb").read()).hexdigest() == a["sha256"] else "MISMATCH", f)
PY
```

## 2. Sign the inventory

Sign with the dedicated release key, not the git authentication key:

```sh
KEY=~/.ssh/my-github-com_release_signing_ed25519
PRINCIPAL=1834666+synergiator@users.noreply.github.com
printf '%s %s\n' "$PRINCIPAL" "$(cat $KEY.pub)" > SHA256SUMS.allowed_signers
ssh-keygen -Y sign -f $KEY -n file SHA256SUMS
```

`SHA256SUMS.allowed_signers` is published next to the signature so a consumer
needs nothing from us to verify.

The key is registered on GitHub only as an SSH **signing** key. It cannot
authenticate to GitHub. Test that it cannot, if you ever need to be sure:

```sh
ssh -F /dev/null -T -i $KEY git@github.com
# -> Permission denied (publickey)
```

`-F /dev/null` is what answers the question. Without it, `~/.ssh/config`'s
`Host github.com` block offers the authentication key as a fallback and the
test appears to pass even though the signing key was never accepted.

## 3. Tag and publish

Tags are namespaced by project, because one repository holds many candidates.
Sign the tag (`-s`, not `-a`): a tag is signed by `git tag -s` using the same
commit signing configuration, and GitHub reports an unsigned tag as
`verification: unsigned`. Annotated-but-unsigned is the easy mistake; verify with
`git verify-tag "$TAG"` before pushing.

```sh
TAG=apache-cloudstack-terraform-provider/0.7.0-shadow.224ce17
git tag -s "$TAG" -m "CloudStack Terraform Provider shadow candidate 0.7.0-shadow.224ce17"
git push origin "$TAG"

gh release create "$TAG" --repo synergiator/shadow-candidates --prerelease \
  --title "0.7.0-shadow.224ce17 — CloudStack Terraform Provider shadow candidate (Tier 2)" \
  --notes-file notes.md \
  *.zip *.tar.gz snapshot-publisher-<candidate>.integration.json \
  snapshot-publisher-<candidate>.README.md \
  snapshot-publisher-<candidate>.ACCEPTANCE-EVIDENCE.md \
  SHA256SUMS SHA256SUMS.sig SHA256SUMS.allowed_signers
```

Prerelease, never latest.

## 4. Verify as an anonymous consumer

This is the step that makes a release published. Do all four, and read the
output of each:

```sh
# a stranger, with no credentials
gh release download "$TAG" --repo synergiator/shadow-candidates
ssh-keygen -Y verify -f SHA256SUMS.allowed_signers -I 1834666+synergiator@users.noreply.github.com \
  -n file -s SHA256SUMS.sig < SHA256SUMS
sha256sum -c SHA256SUMS

# and the archive actually installs
unzip -q terraform-provider-cloudstack_*_linux_amd64.zip -d ex
# rename to a valid SemVer version and place in a filesystem mirror, then:
tofu init
```

The first three prove the bytes we published are the bytes we hashed and that
we signed them. The last proves a consumer can install it without our help.

## 5. Traps

- **Uppercase prerelease identifiers do not resolve.** `0.7.0-SNAPSHOT-224ce17`
  and `0.7.0-RC.1` are rejected by Terraform and OpenTofu; `0.7.0-shadow.224ce17`
  resolves. The error never mentions the version string.
- **Short provider addresses resolve elsewhere.** `cloudstack/cloudstack` resolves
  at `registry.opentofu.org`, so a `registry.terraform.io` mirror include never
  matches. Use the full address.
- **The provider binary embeds no version or commit.** Identity lives in the
  archive filename and the manifest, so rename the archive to the SemVer version
  before putting it in a mirror.
- **`TF_ACC_PROVIDER_NAMESPACE=hashicorp` and
  `TF_ACC_PROVIDER_HOST=registry.opentofu.org` are mandatory** against OpenTofu
  for this provider's test suite: `terraform-plugin-testing` v1.7.0 emits the
  legacy namespace `-`, which OpenTofu rejects before any test runs.

## 6. If something is wrong after publication

Do not silently replace a published archive. Record what was withdrawn, why, and
which digests were affected. If the error is a signature or identity mistake,
re-sign the inventory, re-upload it, and record the correction in the candidate
record.
