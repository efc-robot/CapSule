"""Build metadata views without importing Skill code or connecting to devices."""
from collections import defaultdict
from pathlib import Path
import hashlib
import re
import unicodedata

import yaml


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_documents(root, pattern):
    for path in sorted(root.glob(pattern)):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        require(isinstance(data, dict), f"Expected metadata mapping in {path}")
        yield dict(data, path=path.relative_to(root).as_posix())


def fields(item, names):
    for name in names.split():
        value = item.get(name)
        require(isinstance(value, str) and value.strip(), f"Missing {name} in {item.get('id', item)}")
    if "id" in item:
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", item["id"]), f"Invalid ID {item['id']}")


def version_key(item):
    fields(item, "id version")
    require(re.fullmatch(r"\d+\.\d+\.\d+", item["version"]), f"Invalid version for {item['id']}")
    return item["id"] + "@" + item["version"]


def indexed(root, pattern):
    result = {}
    for item in load_documents(root, pattern):
        key = version_key(item)
        require(key not in result, f"Duplicate {pattern} {key}")
        result[key] = item
    return result


def recommendations(root, versions):
    """External pins override legacy flags. A new release alone never promotes itself."""
    pins = {}
    for pin in load_documents(root, "registry/recommendations/**/*.yaml"):
        fields(pin, "skill version reason")
        key = tuple(pin["skill"].split("/"))
        require(key in versions and key not in pins, f"Unknown or duplicate pin {key}")
        require(pin["path"] == f"registry/recommendations/{pin['skill']}.yaml", f"Misplaced pin {key}")
        pins[key] = pin
    for key, group in versions.items():
        available = {path.parent.name: doc for path, doc in group}
        if key not in pins:
            legacy = [v for v, doc in available.items() if doc.get("recommended")]
            require(len(legacy) <= 1, f"Ambiguous legacy default for {key}")
            require(legacy or len(group) == 1, f"Add a reviewed default for {key}")
            pins[key] = {"skill": "/".join(key), "version": legacy[0] if legacy else next(iter(available)),
                         "reason": "Legacy selection" if legacy else "Only registered version"}
        require(pins[key]["version"] in available, f"Unknown recommended version for {key}")
    return pins


def capability_index(root, skills, source_categories):
    by_key = {s["environment"] + "/" + s["id"]: s for s in skills}
    domains = {}
    actions = {}
    terms = {}
    for domain in load_documents(root, "capabilities/*.yaml"):
        fields(domain, "id zh en source_category owner")
        key = domain["id"]
        require(key not in domains and domain["source_category"] in source_categories, domain["path"])
        require(Path(domain["path"]).stem == key, f"Domain filename must match {key}")
        require(isinstance(domain.get("actions"), list) and domain["actions"], f"Empty domain {key}")
        domains[key] = domain
        for name in domain.get("related", []):
            require(name in by_key, f"Missing related Skill {name}")
            by_key[name].setdefault("related_domains", []).append(key)
        for action in domain["actions"]:
            fields(action, "id zh en success_zh success_en")
            aid = action["id"]
            require(aid not in actions, f"Duplicate action {aid}")
            actions[aid] = action
            action["domain"] = key
            for field in ("aliases", "skills", "sources"):
                values = action.setdefault(field, [])
                require(isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values)
                        and len(set(values)) == len(values), f"Invalid {field} in {aid}")
            for term in [aid, action["zh"], action["en"], *action["aliases"]]:
                norm = " ".join(unicodedata.normalize("NFKC", term).casefold().split())
                require(terms.setdefault(norm, aid) == aid, f"Ambiguous action alias {term}")
            for src in action["sources"]:
                require((root/src).resolve().is_relative_to(root/"archive/source") and
                        (root/src).is_file() and src.startswith("archive/source/") and ".." not in src,
                        f"Missing archive example {src}")
    for name, skill in by_key.items():
        require(isinstance(skill["capabilities"], list), f"Invalid action IDs in {name}")
        for aid in skill["capabilities"]:
            require(aid in actions, f"Unknown action {aid} in {name}")
            refs = actions[aid]["skills"]
            if name not in refs:
                refs.append(name)
    for aid, action in actions.items():
        require(action["skills"] or action["sources"], f"Action {aid} needs an example")
        for name in action["skills"]:
            require(name in by_key, f"{aid} refers to missing Skill {name}")
            skill = by_key[name]
            if aid not in skill["capabilities"]:
                skill["capabilities"].append(aid)
    for name, skill in by_key.items():
        require(skill["capabilities"], f"Unclassified Skill {name}")
        direct = {actions[a]["domain"] for a in skill["capabilities"]}
        skill["domains"] = sorted(direct.union(skill.get("related_domains", [])))
    return list(domains.values())


def build_registry(root, skills, manifests, scenes, source_categories):
    domains = capability_index(root, skills, source_categories)
    action_ids = {a["id"] for d in domains for a in d["actions"]}
    for key, manifest in manifests.items():
        require(set(manifest.get("capabilities", [])) <= action_ids, f"Unknown action in {key}")
    parts = {kind: indexed(root, f"embodiments/{kind}/**/*.yaml")
             for kind in ("robots", "grippers", "sensors")}
    configs = indexed(root, "embodiments/configurations/**/*.yaml")
    for key, config in configs.items():
        fields(config, "zh en robot gripper")
        require(config["robot"] in parts["robots"] and config["gripper"] in parts["grippers"],
                f"Unknown robot or gripper in {key}")
        require(isinstance(config.get("sensors"), list) and
                all(s in parts["sensors"] for s in config["sensors"]), f"Unknown sensor in {key}")
        robot = parts["robots"][config["robot"]]
        fields(robot, "platform")
        require(type(robot.get("arms")) is int and robot["arms"] > 0, key)
        config.update(platform=robot["platform"], arms=robot["arms"])
    scene_map = {s["environment"] + "/" + version_key(s): s for s in scenes}
    variants = indexed(root, "scenes/variants/**/*.yaml")
    for key, item in variants.items():
        fields(item, "zh en base embodiment initial_state goal calibration frame")
        require(item["base"] in scene_map and item["embodiment"] in configs, f"Unknown variant reference {key}")
        base = scene_map[item["base"]]
        require(configs[item["embodiment"]]["platform"] in base["platforms"], f"Platform mismatch {key}")
        require(isinstance(item.get("objects"), list) and item["objects"], f"Missing objects in {key}")
        item["environment"] = base["environment"]
    evidence = {}
    for event in load_documents(root, "evidence/*/*.yaml"):
        fields(event, "id skill criteria scope result zh en artifact source_sha256 intervention")
        key = event["id"]
        env = event["path"].split("/")[1]
        require(key not in evidence and event["skill"] in manifests, f"Duplicate or unknown evidence reference {key}")
        require(env in {"real", "sim", "offline"} and event["scope"] in {env, "field-observation"},
                f"Invalid evidence scope {key}")
        require(event["result"] in {"passed", "partial", "failed", "stopped"}, key)
        target = manifests[event["skill"]]
        if env != "offline" or "variant" in event or "embodiment" in event:
            variant = variants.get(event.get("variant"))
            require(variant and variant["embodiment"] == event.get("embodiment"), f"Missing setup for {key}")
            require(env in {"offline", variant["environment"]}, f"Evidence environment mismatch {key}")
            require(env == "offline" or target["environment"] in {"shared", env}, f"Skill mismatch {key}")
            config = configs[event["embodiment"]]
            require(not target["platforms"] or config["platform"] in target["platforms"], key)
            require((target.get("arm_count") or 0) <= config["arms"], key)
        artifact = (root / event["artifact"]).resolve()
        require(artifact.is_relative_to(root) and artifact.is_file() and not Path(event["artifact"]).is_absolute(), key)
        require(re.fullmatch("[a-f0-9]{64}", event["source_sha256"]), f"Missing original digest {key}")
        if event["scope"] == "field-observation":
            require(env == "real" and event["result"] != "passed", f"Field note cannot certify a version: {key}")
        else:
            require(hashlib.sha256(artifact.read_bytes()).hexdigest() == event["source_sha256"], f"Changed evidence {key}")
        event["environment"] = env
        evidence[key] = event
    links = defaultdict(list)
    for item in evidence.values():
        links[item["skill"]].append(item["id"])
    for skill in skills:
        name = skill["environment"] + "/" + skill["id"] + "@" + skill["recommended_version"]
        skill["observations"] = links[name]
    return dict(domains=domains, parts=parts, embodiments=configs, variants=variants, observations=evidence)


def render_registry(registry, skills, english):
    lang = "en" if english else "zh"
    suffix = ".en.md" if english else ".md"
    by_key = {s["environment"] + "/" + s["id"]: s for s in skills}
    lines = [
        "# Find a Skill by goal · Capability" if english else "# 按动作找能力 · Capability", "",
        "[中文](capabilities.md) · [Propose a new action](../CONTRIBUTING.en.md#add-capability)" if english else
        "[English](capabilities.en.md) · [每位贡献者都可以提出新动作](../CONTRIBUTING.md#add-capability)", "",
        "Match the success criterion first. Links show candidates, including experimental adapters. Check version evidence before use." if english else
        "先比较完成条件。闭爪、建立夹持、抓起并试抬各有判据。点击候选查看执行条件及验证范围。", "",
        f"[Library](README{suffix}) · [Scenes](scenes{suffix}) · [Experience](experience{suffix}) · [JSON](catalog.json)", "",
        "| Domain | Sources |" if english else "| 动作领域 | 基础设施源码 |", "| --- | --- |"]
    for d in registry["domains"]:
        lines.append(f"| [{d[lang]}](#{d['id']}) | [↗](infrastructure-assets{suffix}#category-{d['source_category']}) |")
    for d in registry["domains"]:
        lines.extend(["", f'<a id="{d["id"]}"></a>', "", "## " + d[lang], "",
                      "| Action | Acceptance | Candidate implementations |" if english else
                      "| 动作 | 完成条件 | 候选实现 |", "| --- | --- | --- |"])
        for a in d["actions"]:
            links = []
            for name in a["skills"]:
                row = by_key[name]
                links.append(f"[{name}]({row['spec_'+lang]}) {row['level']}")
            links.extend(f"[{Path(src).name}](../{src})" for src in a["sources"])
            lines.append(f"| {a[lang]} · {a['id']} | {a['success_'+lang]} | {' · '.join(links)} |")
        if d.get("related"):
            links = [f"[{name}]({by_key[name]['spec_'+lang]})" for name in d["related"]]
            lines.extend(["", ("Related · " if english else "相关步骤 · ") + " · ".join(links)])
    for field, title in [("embodiments", "Embodiments" if english else "机器人本体"),
                         ("variants", "Scene variants" if english else "场景变体"),
                         ("observations", "Evidence" if english else "追加证据")]:
        lines.extend(["", "## " + title, ""])
        for key, item in registry[field].items():
            line = f"- [{key}](../{item['path']}) · {item[lang]}"
            if field == "observations":
                line += f" · {item['skill']} · {item['result']} · [↗](../{item['artifact']})"
            lines.append(line)
    return "\n".join(lines)
