"""Compare a contribution with its base revision. Print same-action candidates for review."""
import argparse
from collections import defaultdict
import json
import os
from pathlib import Path
import subprocess

import yaml

ROOT = Path(__file__).resolve().parents[1]
RELEASED = ("skills/", "scenes/", "embodiments/", "archive/source/", "evidence/", "experience/")


def validate_changes(base, root=ROOT):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root).decode("utf8")

    if "library/catalog.json" not in git("ls-tree", "--name-only", base, "--", "library/catalog.json").splitlines():
        raise ValueError("Check against a CapSule base revision")
    previous = json.loads(git("show", base + ":library/catalog.json"))
    catalog = json.loads((root / "library/catalog.json").read_text(encoding="utf8"))
    files = git("ls-tree", "-rz", "--name-only", base, "--", *RELEASED).split("\0")
    protected = set(files)
    changes = git("diff", "--no-renames", "--name-only", "-z", base, "--", *RELEASED)
    packages = {name.rsplit("/", 1)[0] for name in files if name.endswith(("/skill.yaml", "/scene.yaml"))}
    untracked = git("ls-files", "-z", "--others", "--exclude-standard", "--", *RELEASED)
    for path in filter(None, (changes + untracked).split("\0")):
        if path in protected or "/".join(path.split("/")[:4]) in packages:
            raise ValueError(f"Published asset is immutable: {path}. Append a new version or observation.")
    original = {(s["environment"],s["id"]):s for s in previous["skills"]}
    existing = defaultdict(list)
    for skill in catalog["skills"]:
        key = skill["environment"], skill["id"]
        for action in skill["capabilities"]:
            existing[action].append("/".join(key))

    summary = ["## Capability review"]
    for skill in catalog["skills"]:
        key = skill["environment"], skill["id"]
        old = original.get(key, {})
        added = set(skill["versions"]) - set(old.get("versions", []))
        if not added:
            continue
        name = "/".join(key)
        for version in sorted(added):
            path = root / "skills" / name / version / "skill.yaml"
            manifest = yaml.safe_load(path.read_text(encoding="utf8"))
            if "recommended" in manifest:
                raise ValueError(f"Move the default selection outside {path}")
            if not manifest.get("capabilities"):
                raise ValueError(f"Declare action IDs in {path}")
            for action in manifest["capabilities"]:
                peers = [s for s in existing[action] if s != name]
                summary.append(f"- {name}@{version} · {action} · related: " + (", ".join(peers) or "—"))
    def action_ids(data):
        return {a["id"] for d in data.get("domains", []) for a in d["actions"]}

    if not action_ids(previous) <= action_ids(catalog):
        raise ValueError("Preserve existing action IDs")
    if not {d["id"] for d in previous.get("domains", [])} <= {d["id"] for d in catalog["domains"]}:
        raise ValueError("Preserve existing domain IDs")
    for section in ("embodiments", "variants", "observations"):
        if not previous.get(section, {}).keys() <= catalog[section].keys():
            raise ValueError(f"Preserve existing {section} references")
    return "\n".join(summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="Base commit SHA or a locally available base ref")
    args = parser.parse_args()
    base = subprocess.check_output(["git", "rev-parse", "--verify", "--end-of-options",
                                    args.base + "^{commit}"], cwd=ROOT, text=True).strip()
    report = validate_changes(base)
    print(report)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as output:
            print(report, file=output)
