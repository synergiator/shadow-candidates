# Acceptance evidence — 2026-12-21

Two separate runs. Both used the **published** source archive (sha256
`78ba8be3cc65391ed68798ddb452532e523b4a00de6ced0c99ce3b584addcf6d`), not the
authoring worktree, so the evidence describes the artefact a consumer can obtain.

Producer: `linux_amd64`, Go 1.23.0, OpenTofu 1.13.10.

## 1. Simulator — six tests, all pass

CloudStack simulator 4.22.0.0 in Docker, project `terraform` created as CI does.

```
TF_ACC=1                                    PASS
TF_ACC_PROVIDER_NAMESPACE=hashicorp
TF_ACC_PROVIDER_HOST=registry.opentofu.org

--- PASS: TestAccIPAddressDataSource_project        (4.91s)
--- PASS: TestAccSshKeyPairDataSource_project       (1.51s)
--- PASS: TestAccVolumeDataSource_project           (2.49s)
--- PASS: TestAccCloudStackCluster_import           (8.14s)
--- PASS: TestAccCloudStackInstance_scale          (31.08s)
--- PASS: TestAccCloudStackPod_import               (5.87s)
PASS   ok  .../cloudstack  54.023s
```

Build gates from the same archive: `go build ./...` exit 0, `gofmt -l cloudstack`
empty, `go vet ./...` exit 0. Unit suite with `TF_ACC` unset: `ok .../cloudstack
0.047s`.

### A harness requirement worth recording

The two `TF_ACC_PROVIDER_*` variables are mandatory against OpenTofu.
`terraform-plugin-testing` v1.7.0 defaults to emitting the legacy provider
namespace `-` against `registry.terraform.io`
(`helper/resource/plugin.go:155`), and OpenTofu rejects that combination:

```
Error parsing ... as a provider address: Invalid provider namespace:
The legacy provider namespace "-" can be used only with hostname registry.opentofu.org.
```

Every test fails in ~0.15s at `init` before reaching the provider. This is a
harness/OpenTofu incompatibility, not a defect in the candidate: with the two
variables set the same six tests pass. Anyone reproducing this run needs them.

## 2. Real backend — zvci, four PRs verified differentially

Target: a private CloudStack 4.20.3.1 deployment, project `zvci`
(`080d7286-bfa7-4f3d-8023-fd83876421fa`), account `pet84710`. **Read-only**: no
resource was created, modified or destroyed, and the sweep after the run found
the same network and public IP as before it.

Method: build the provider from each tree, install it via OpenTofu
`dev_overrides`, run the same configuration against both, and compare. `PATCHED`
is the published archive `224ce17`; `BASE` is upstream `bcd7ac3` with none of the
eight PRs.

| PR | Behaviour | PATCHED | BASE |
|---|---|---|---|
| #369 | `data.cloudstack_ipaddress` with `project = "zvci"` | resolved `153.97.176.70` → id `9f94f16d` | `Can't configure a value for "project"` — argument does not exist |
| #371 | `data.cloudstack_ssh_keypair` with `project = "zvci"` | accepted, queried the project scope | `Unsupported argument` |
| #372 | `data.cloudstack_template` with `project` | attribute present and usable | attribute absent |
| #375 | `data.cloudstack_template.size` | `"21474836480"` (20 GiB) | `null` — value silently dropped |

The `#375` result is the clearest defect demonstration: base has `size` in the
schema but calls `d.Set("size", template.Size)` with an `int64` into a `string`
attribute, the SDK rejects it, and the field is left null with no error. The
patch formats the integer first. Measured on both trees:

```
BASE      sz_isnull = true    sz_len = -1
PATCHED   sz_isnull = false   sz_len = 11    sz_direct = "21474836480"
```

### What could not be run live, and why

The four mutating PRs are simulator-verified only:

| PR | Reason it cannot run against zvci |
|---|---|
| #323 VM scaling | config hard-codes `zone = "Sandbox-simulator"`, `template = "CentOS 5.6 (64-bit) no GUI (Simulator)"`, `service_offering = "Small Instance"` — none exist on the live cloud |
| #218 firewall rules | depends on an isolated network; `DefaultIsolatedNetworkOfferingWithSourceNatService` is **Disabled** in zvci |
| #364 quota precheck | simulator-shaped offerings and project assumptions |
| #367 pod/cluster import | provisions a **zone, pod and cluster**. Not acceptable on a live production cloud under any script |

Running those live would mean editing upstream test configs and creating
datacentre infrastructure on a production system. That is a decision for the
upstream project and the cloud's owners, not something a shadow candidate
should do silently.

## Reproducing the simulator run

```bash
docker run -d --name sim -p 18080:8080 apache/cloudstack-simulator:4.22.0.0
docker exec sim python /root/tools/marvin/marvin/deployDataCenter.py -i /root/setup/dev/advanced.cfg
# issue keys, then create project "terraform" (see .github/actions/setup-cloudstack/action.yml)

export TF_ACC=1
export TF_ACC_PROVIDER_NAMESPACE=hashicorp
export TF_ACC_PROVIDER_HOST=registry.opentofu.org
export CLOUDSTACK_API_URL=http://localhost:18080/client/api
go test ./cloudstack -run 'TestAccIPAddressDataSource_project|TestAccSshKeyPairDataSource_project|TestAccVolumeDataSource_project|TestAccCloudStackInstance_scale|TestAccCloudStackCluster_import|TestAccCloudStackPod_import' -v -timeout 60m
```

## What this evidence does not establish

- Nothing about the archives' bytes being the tested tree: the binary embeds no
  version or commit. The source archive hash is the reproducible link.
- Nothing about arm64, which remains compile-verified only.
- Nothing about the four mutating PRs against a real backend.
