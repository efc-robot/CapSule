"""Offline, read-only CapSule Library CLI. No Skill module is imported."""
import argparse
from importlib.metadata import PackageNotFoundError, version
from importlib.util import find_spec
import json
from pathlib import Path
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent


def load(name):
    path = ROOT / "library" / (name + ".json")
    text = path.read_text(encoding="utf-8")
    if text.startswith("version https://git-lfs"):
        raise ValueError(f"Missing LFS object. Run git lfs pull --include=library/{name}.json")
    return json.loads(text)


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def select_key(query, keys):
    if query in keys:
        return query
    matches = [k for k in keys if k.split("@")[0] == query or k.split("/")[-1].split("@")[0] == query]
    if not matches:
        raise ValueError(f"Unknown ID: {query}")
    if len(matches) != 1:
        raise ValueError("Ambiguous ID. Choose " + ", ".join(matches))
    return matches[0]


def compatible_candidates(catalog, options):
    config = None
    if options.embodiment:
        config = catalog["embodiments"][select_key(options.embodiment, catalog["embodiments"])]
    terms = {}
    for domain in catalog["domains"]:
        for action in domain["actions"]:
            terms[action["id"]] = [domain["id"], domain["zh"], domain["en"],
                                   action["id"], action["zh"], action["en"], *action["aliases"]]
    query = normalize(options.query)
    hits = []
    for row in catalog["skills"]:
        if options.env and row["environment"] != options.env:
            continue
        if options.level and row["level"] != options.level:
            continue
        if options.capability and options.capability not in row["capabilities"]:
            continue
        if options.execution and options.execution != row["execution_status"]:
            continue
        if options.platform and options.platform not in row["platforms"]:
            continue
        if config and (config["platform"] not in row["platforms"] or
                       (row["arm_count"] or 0) > config["arms"]):
            continue
        labels = [v for aid in row["capabilities"] for v in terms[aid]]
        key = row["environment"] + "/" + row["id"]
        words = [normalize(v) for v in [key, row["id"], *labels]]
        body = " ".join(words + [normalize(row["description"]), normalize(row["description_zh"])])
        if not all(w in body for w in query.split()):
            continue
        hits.append((query not in words, key, row))
    for _, key, row in sorted(hits):
        yield dict(kind="skill", ref=key+"@"+row["recommended_version"], level=row["level"],
                   execution=row["execution_status"], capabilities=row["capabilities"],
                   summary=row["description_zh"], description=row["description"], manifest=row["manifest"][3:])
    if options.include_source and not (options.level or options.platform or config or options.execution or options.capability):
        for row in load("source-assets")["source_files"]:
            if options.env and options.env != row["environment"]:
                continue
            text = normalize(" ".join([row["summary"], row["public_path"], *row.get("imports", [])]))
            if all(word in text for word in query.split()):
                yield dict(kind="source", ref=row["public_path"], summary=row["summary"],
                           entrypoint=row["entrypoint"], publication=row["publication"])


def inspect_version(ref, records, catalog):
    row = records[ref]
    related = [e for e in catalog["observations"].values() if e["skill"] == ref]
    metadata = next(s for s in catalog["skills"] if s["environment"] == row["environment"] and s["id"] == row["id"])
    return dict(ref=ref, **row, observations=related, default_selection=metadata["selection"],
                family_capabilities=metadata["capabilities"])


def dependency_tree(ref, records, branch=()):
    if ref in branch:
        raise ValueError("Dependency cycle: " + " -> ".join(branch + (ref,)))
    if ref not in records:
        raise ValueError(f"Missing version: {ref}")
    return dict(ref=ref, dependencies=[dependency_tree(k, records, branch+(ref,))
                                       for k in records[ref]["skill_dependencies"]])


def doctor(ref, records):
    """Inspect the pinned dependency closure. Missing imports can be host-provided."""
    pending = [ref]
    checked = {}
    while pending:
        key = pending.pop()
        if key in checked:
            continue
        if key not in records:
            raise ValueError(f"Missing version: {key}")
        row = records[key]
        pending.extend(row["skill_dependencies"])
        modules = {s.split(".")[0] for s in row["observed_imports"] if not s.startswith(".")}
        local = {Path(p).stem for p in row["inspected_source_files"]}
        missing = sorted(m for m in modules - local if m and m not in sys.stdlib_module_names and find_spec(m) is None)
        files = row["inspected_source_files"] + [row["manifest"]]
        checked[key] = dict(execution=row["execution_status"], unresolved_imports=missing,
                            missing_files=[p for p in files if not (ROOT/p).is_file()],
                            declared=row["declared_dependencies"], preconditions=row["preconditions"])
    return dict(scope="Static inspection only. Confirm host, adapters, units and site calibration separately.",
                versions=checked)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="Search IDs, bilingual goals, aliases and descriptions")
    search.add_argument("query", nargs="?", default="")
    search.add_argument("--env", "--environment", choices=["sim", "real", "shared"])
    search.add_argument("--kind", choices=["skills", "scenes", "variants", "embodiments", "observations", "experience", "domains"], default="skills")
    search.add_argument("--level", choices=[f"L{i}" for i in range(5)])
    search.add_argument("--platform")
    search.add_argument("--capability", help="Exact action ID")
    search.add_argument("--execution", choices=["adapter-required", "offline-verified", "source-only"])
    search.add_argument("--embodiment", help="Filter by registered platform and available arms")
    search.add_argument("--include-source", action="store_true", help="Include source matches without level or hardware filters")
    search.add_argument("--offset", type=int, default=0)
    search.add_argument("--limit", type=int, default=20)
    for command in ["inspect", "tree", "doctor"]:
        sub = commands.add_parser(command)
        sub.add_argument("skill", metavar="[ENV/]ID[@VERSION]", nargs="?" if command == "doctor" else None)
    options = parser.parse_args()
    try:
        catalog = load("catalog")
        if options.command == "search":
            if options.limit < 1 or options.offset < 0:
                parser.error("Use a positive limit and nonnegative offset")
            if options.kind == "skills":
                hits = list(compatible_candidates(catalog, options))
            else:
                if any([options.level, options.include_source, options.platform, options.embodiment,
                        options.capability, options.execution]):
                    parser.error("Use the skill view for level, source and hardware filters")
                data = catalog[options.kind]
                rows = data.values() if isinstance(data, dict) else data
                hits = [r for r in rows if (not options.env or r.get("environment") == options.env)
                        and all(t in normalize(json.dumps(r, ensure_ascii=False))
                                for t in normalize(options.query).split())]
            result = dict(total=len(hits), offset=options.offset,
                          results=hits[options.offset:options.offset+options.limit])
        elif options.command == "doctor" and not options.skill:
            packages = {}
            for name in ["numpy", "mujoco", "PyYAML", "jsonschema", "playwright"]:
                try:
                    packages[name] = version(name)
                except PackageNotFoundError:
                    packages[name] = None
            result = dict(python=sys.version, packages=packages, scope="Offline tools and replay",
                          missing_lfs=[p.as_posix() for p in [Path("library/source-assets.json"),
                                       Path("scenes/sim/ex001-tower-65/1.0.0/replay/scene.xml")]
                                       if not (ROOT/p).is_file() or is_pointer(ROOT/p)])
        else:
            records = {r["environment"]+"/"+r["id"]+"@"+r["version"]: r
                       for r in load("usage-index")["versions"]}
            defaults = {s["environment"]+"/"+s["id"]: s["recommended_version"] for s in catalog["skills"]}
            name, _, requested = options.skill.partition("@")
            key = select_key(name, defaults)
            ref = key + "@" + (requested or defaults[key])
            if ref not in records:
                raise ValueError(f"Unknown version: {ref}")
            if options.command == "tree":
                result = dependency_tree(ref, records)
            elif options.command == "doctor":
                result = doctor(ref, records)
            else:
                result = inspect_version(ref, records, catalog)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


def is_pointer(path):
    with path.open("rb") as stream:
        return stream.read(32).startswith(b"version https://git-lfs")


if __name__ == "__main__":
    main()
