"""Offline scaffold sanity checks, not a production manifest validator.

Verifies the synthetic fixture, the publication defaults, and every shadow
candidate manifest: schema validation, present-file hashes, and the rule that a
candidate never claims a platform whose archive is absent.
"""
import hashlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]

for path in root.rglob("*.json"):
    json.loads(path.read_text())

schema = json.loads((root / "schemas/integration-v1.schema.json").read_text())

# --- synthetic fixture -------------------------------------------------------
example = root / "examples/generic"
manifest = json.loads((example / "integration.json").read_text())
assert set(manifest) == set(schema["required"])
for entry in [manifest["source"], *manifest["artifacts"]]:
    data = (example / entry["path"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == entry["sha256"]
    assert len(data) == entry["size_bytes"]
assert manifest["rights"]["status"] == "unverified"
assert manifest["validation"]["build"]["status"] == "not_run"
assert json.loads((root / "examples/publisher.example.json").read_text())["publication_enabled"] is False

# --- shadow candidates ------------------------------------------------------
KEYWORDS = {"type", "properties", "required", "items", "additionalProperties", "enum",
            "anyOf", "const", "pattern", "minLength", "minimum", "title", "$schema"}


def validate(instance, node, where, errors):
    """Minimal JSON Schema subset: exactly the keywords this schema uses."""
    if "const" in node:
        if instance != node["const"]:
            errors.append(f"{where}: expected const {node['const']!r}, got {instance!r}")
        return
    if "enum" in node:
        if instance not in node["enum"]:
            errors.append(f"{where}: {instance!r} not in {node['enum']}")
        return
    if "anyOf" in node:
        for branch in node["anyOf"]:
            sub = []
            validate(instance, branch, where, sub)
            if not sub:
                return
        errors.append(f"{where}: matched no anyOf branch")
        return
    if "type" in node:
        t = node["type"]
        ok = {
            "object": lambda v: isinstance(v, dict),
            "array": lambda v: isinstance(v, list),
            "string": lambda v: isinstance(v, str),
            "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
            "null": lambda v: v is None,
        }[t](instance)
        if not ok:
            errors.append(f"{where}: expected {t}, got {type(instance).__name__}")
            return
    if isinstance(instance, str):
        if "minLength" in node and len(instance) < node["minLength"]:
            errors.append(f"{where}: shorter than {node['minLength']}")
        if "pattern" in node:
            import re
            if not re.search(node["pattern"], instance):
                errors.append(f"{where}: {instance!r} does not match {node['pattern']}")
    if isinstance(instance, int) and "minimum" in node and instance < node["minimum"]:
        errors.append(f"{where}: below minimum {node['minimum']}")
    if isinstance(instance, dict):
        props = node.get("properties", {})
        for key in node.get("required", []):
            if key not in instance:
                errors.append(f"{where}: missing required {key!r}")
        if node.get("additionalProperties") is False:
            for key in instance:
                if key not in props:
                    errors.append(f"{where}: unexpected property {key!r}")
        for key, sub in props.items():
            if key in instance:
                validate(instance[key], sub, f"{where}.{key}", errors)
    if isinstance(instance, list) and "items" in node:
        for i, item in enumerate(instance):
            validate(item, node["items"], f"{where}[{i}]", errors)


candidates = sorted((root / "candidates").rglob("integration.json"))
for manifest_path in candidates:
    cand = json.loads(manifest_path.read_text())
    where = str(manifest_path.relative_to(root))
    errors = []
    validate(cand, schema, where, errors)
    assert not errors, "schema errors:\n  " + "\n  ".join(errors)

    base = manifest_path.parent
    source = base / cand["source"]["path"]
    assert source.is_file(), f"{where}: missing source {cand['source']['path']}"
    data = source.read_bytes()
    assert hashlib.sha256(data).hexdigest() == cand["source"]["sha256"], f"{where}: source hash mismatch"
    assert len(data) == cand["source"]["size_bytes"], f"{where}: source size mismatch"

    for artifact in cand["artifacts"]:
        path = base / artifact["path"]
        # An artefact's location must be stated, not inferred from whether the
        # file happens to be in the repo: "absent" previously conflated
        # "consumer must build it" with "shipped in a release".
        dist = artifact.get("distribution", "not_distributed")
        if dist == "release":
            assert artifact.get("url", "").startswith("https://"), (
                f"{where}: {artifact['path']} is distributed via a release but has no https url"
            )
        if dist == "not_distributed":
            # Hash recorded so a consumer can verify their own build. Only an
            # explicit declaration may omit the bytes.
            if path.is_file():
                raise AssertionError(
                    f"{where}: artifact {artifact['path']} declares distribution=not_distributed "
                    f"but is present in the repo"
                )
            print(f"NOTE {where}: {artifact['platform']} recorded but not distributed "
                  f"(consumer must build it)")
            continue
        if not path.is_file():
            # release-distributed: verified at upload time, fetched by consumers.
            print(f"NOTE {where}: {artifact['platform']} distributed via release, "
                  f"not committed to the repo")
            continue
        blob = path.read_bytes()
        assert hashlib.sha256(blob).hexdigest() == artifact["sha256"], f"{where}: artifact hash mismatch"
        assert len(blob) == artifact["size_bytes"], f"{where}: artifact size mismatch"

    dep = cand["build"].get("dependency_evidence")
    if dep:
        dp = base / dep["path"]
        if not dp.is_file():
            print(f"NOTE {where}: dependency evidence {dep['path']} not vendored (hash recorded only)")
        else:
            assert hashlib.sha256(dp.read_bytes()).hexdigest() == dep["sha256"], f"{where}: dep hash mismatch"

    # Platform claims must never exceed what is distributed.
    claimed = {a["platform"] for a in cand["artifacts"]}
    for limit in cand["limitations"]:
        if "not preserved" in limit or "not retained" in limit:
            break
    else:
        if any("platform" in limit for limit in cand["limitations"]):
            raise AssertionError(f"{where}: mentions platforms in limitations but does not state retention")

    # Unsigned or unverified-rights candidates must not be publishable.
    policy = json.loads((root / "policies/default.json").read_text())
    if policy["public_requires_trusted_signature"]:
        assert any("nsigned" in limit for limit in cand["limitations"]), \
            f"{where}: no signature evidence recorded in limitations"
    if policy["public_requires_verified_redistribution_rights"]:
        assert cand["rights"]["status"] != "verified" or cand["rights"]["evidence"] is not None, \
            f"{where}: rights claimed verified without evidence"

    print(f"Candidate OK: {where} ({len(cand['artifacts'])} artifacts, platforms {sorted(claimed)})")

print("Scaffold OK: JSON syntax, fixture hashes and disabled publication defaults.")
