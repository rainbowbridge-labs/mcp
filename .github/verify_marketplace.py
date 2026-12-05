"""Validate the committed marketplace against its release inventory without executing it."""
import hashlib
import json
import re
import subprocess
import sys

PLUGIN = "plugins/rainbow-bridge/"
MANIFEST = PLUGIN + "plugin.json"


def git(*args):
    return subprocess.check_output(["git", *args])


def version_at(ref):
    version = json.loads(git("show", f"{ref}:{MANIFEST}"))["version"]
    if not re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version):
        raise ValueError("Invalid marketplace version")
    return version


def payload(ref):
    files = {}
    for item in git("ls-tree", "-rz", ref).split(b"\0"):
        if not item:
            continue
        meta, name = item.decode().split("\t")
        if name.startswith((".github/", "releases/")) or name in {"SECURITY.md", "RELEASES.md"}:
            continue
        mode, kind, obj = meta.split()
        if kind != "blob" or mode not in ("100644", "100755"):
            raise ValueError(f"Unexpected file type: {name}")
        files[name] = {"mode": mode, "sha256": hashlib.sha256(git("cat-file", "blob", obj)).hexdigest()}
    return files


def check(base):
    version = version_at("HEAD")
    record_path = f"releases/{version}.json"
    record = json.loads(git("show", f"HEAD:{record_path}"))
    files = payload("HEAD")
    if record["version"] != version or not re.fullmatch("[a-f0-9]{64}", record["archive_sha256"]):
        raise ValueError("Release record and manifest disagree")
    # Adding a distribution path requires an explicit packaging policy change.
    if set(files) != set(payload("5be41ad40b3ad4ed8bcd19331a3c2aa956e93060")):
        raise ValueError("Unexpected distribution paths")
    if files != record["files"]:
        raise ValueError("Marketplace files or executable modes differ from the release record")
    for manifest in [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]:
        plugin = json.loads(git("show", f"HEAD:{manifest}"))["plugins"][0]
        source = plugin["source"]
        if (source["path"] if isinstance(source, dict) else source) != "./plugins/rainbow-bridge":
            raise ValueError(f"Invalid plugin source in {manifest}")
    if json.loads(git("show", f"HEAD:{PLUGIN}.claude-plugin/plugin.json"))["version"] != version:
        raise ValueError("The Codex and Claude plugin versions disagree")
    if base and base.strip("0"):
        previous = version_at(base)
        old_records = set(git("ls-tree", "-r", "--name-only", base, "releases").decode().splitlines())
        for path in old_records:
            if subprocess.run(["git", "diff", "--quiet", base, "HEAD", "--", path]).returncode:
                raise ValueError(f"A release record changed: {path}")
        new_records = set(git("ls-tree", "-r", "--name-only", "HEAD", "releases").decode().splitlines()) - old_records
        if new_records - {record_path}:
            raise ValueError("Unexpected release records")
        if files != payload(base) and tuple(map(int, version.split("."))) <= tuple(map(int, previous.split("."))):
            raise ValueError(f"Changed package must have a version newer than {previous}")
    print(f"Verified {len(files)} files in Rainbowbridge {version}")


if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "")
