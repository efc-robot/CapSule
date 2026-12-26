"""Validate repository contracts, catalogs, checksums and offline evidence."""
from collections import Counter, defaultdict
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import sys

import yaml
from jsonschema import Draft202012Validator

if __package__:
    from .build_library import public_label
else:
    from build_library import public_label

ROOT = Path(__file__).resolve().parents[1]
ENVIRONMENTS = {'sim', 'real', 'shared'}
SCHEMA = json.loads((ROOT / 'templates/skill.schema.json').read_text(encoding='utf-8'))
REQUIRED = set(SCHEMA['required'])
SCHEMA_VALIDATOR = Draft202012Validator(SCHEMA)
ACTIVE_STATES = {'offline-verified', 'source-only', 'adapter-required'}


def resolve_file(base, name, boundary):
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        raise ValueError(f'Invalid relative file: {name}')
    path = (base / name).resolve()
    if not path.is_relative_to(boundary.resolve()) or not path.is_file():
        raise ValueError(f'Missing or out-of-bound file: {name}')
    return path


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def validate_manifest(root, path):
    doc = yaml.safe_load(path.read_text(encoding='utf-8'))
    if not isinstance(doc, dict):
        raise ValueError(f"{path}: manifest must be a mapping")
    missing = REQUIRED - set(doc)
    if missing:
        raise ValueError(f'{path}: missing fields {sorted(missing)}')
    env, sid, version, _ = path.relative_to(root / 'skills').parts
    if (env, sid, version) != (doc['environment'], doc['id'], str(doc['version'])):
        raise ValueError(f'{path}: manifest path mismatch')
    if env not in ENVIRONMENTS or not re.fullmatch(r'\d+\.\d+\.\d+', version) or doc['level'] not in {'L0','L1','L2','L3','L4'}:
        raise ValueError(f'{path}: invalid environment, level or version')
    if doc['status'] not in {'experimental','partial','verified','deprecated'} or doc['execution_status'] not in ACTIVE_STATES:
        raise ValueError(f'{path}: invalid lifecycle status')
    if doc['status'] in {'partial','verified'} and doc['execution_status'] != 'offline-verified':
        raise ValueError(f'{path}: verification scope missing')
    if doc['status'] == 'experimental' and doc['execution_status'] == 'offline-verified':
        raise ValueError(f'{path}: experimental source must declare its execution boundary')
    if doc['ownership'] != 'original' or not doc['license']:
        raise ValueError(f'{path}: missing ownership or license')
    if not isinstance(doc['description_en'], str) or not doc['description_en'].strip() or not isinstance(doc['description_zh'], str) or not doc['description_zh'].strip():
        raise ValueError(f'{path}: missing bilingual description')
    if doc.get('arm_count') not in (None, 1, 2) or ('recommended' in doc and not isinstance(doc['recommended'], bool)):
        raise ValueError(f'{path}: invalid platform/recommendation fields')
    for key in ('dependencies','platforms','inputs','preconditions','postconditions','evidence','skill_dependencies'):
        if not isinstance(doc.get(key, []), list):
            raise ValueError(f'{path}: {key} must be a list')
    if not all(isinstance(x, str) and x.islower() for x in doc['platforms']):
        raise ValueError(f'{path}: platform IDs must be normalized')
    if not doc['evidence']:
        raise ValueError(f'{path}: evidence must be nonempty')
    for rel in doc['evidence']:
        resolve_file(path.parent, rel, path.parent)
    if doc['status'] in {'partial','verified'}:
        for key in ('coverage','strengths','limitations'):
            if not doc.get(key):
                raise ValueError(f'{path}: missing verified contract {key}')
    entry = doc['entrypoint']
    if not isinstance(entry, str) or ':' not in entry:
        raise ValueError(f'{path}: missing callable entrypoint')
    file, symbol = entry.split(':', 1)
    code = resolve_file(path.parent, file, path.parent)
    tree = ast.parse(code.read_bytes())
    names = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name) and node.value.id in names:
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
    if symbol not in names:
        raise ValueError(f'{path}: missing manifest symbol {symbol}')
    source = doc['source']
    if not isinstance(source, dict):
        raise ValueError(f'{path}: source must be a mapping')
    if source.get('archive_path'):
        archive = resolve_file(root, source['archive_path'], root / 'archive' / 'source')
        if hashlib.sha256(archive.read_bytes()).hexdigest() != source.get('public_sha256'):
            raise ValueError(f'{path}: Skill source digest mismatch')
    schema_errors = list(SCHEMA_VALIDATOR.iter_errors(doc))
    if schema_errors:
        raise ValueError(f'{path}: schema violation: {schema_errors[0].message}')
    return f'{env}/{sid}@{version}', doc


def verify_scene_hashes(root):
    checked = 0
    for sums in (root / 'scenes').rglob('SHA256SUMS'):
        for line in sums.read_text(encoding='utf-8').splitlines():
            digest, name = line.split(maxsplit=1)
            path = resolve_file(sums.parent, name.lstrip('*'), sums.parent)
            if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError(f'{sums}: checksum mismatch {name}')
            checked += 1
    return checked


def validate_dependencies(manifests):
    errors = []
    visiting = set()
    visited = set()

    def visit(key):
        if key in visiting:
            errors.append(f'Circular Skill dependency at {key}')
            return
        if key in visited:
            return
        visiting.add(key)
        for dep in manifests[key].get('skill_dependencies', []):
            if isinstance(dep, str) and dep in manifests:
                visit(dep)
        visiting.remove(key)
        visited.add(key)

    for key, doc in manifests.items():
        visit(key)
        for dep in doc.get('skill_dependencies', []):
            if not isinstance(dep, str) or dep not in manifests:
                errors.append(f'{key}: missing Skill dependency {dep}')
    return errors


def verify_structure(root=ROOT):
    errors = []
    manifests = {}
    versions = defaultdict(set)
    for p in sorted((root / 'skills').glob('*/*/*/skill.yaml')):
        try:
            key, doc = validate_manifest(root, p)
            if key in manifests:
                raise ValueError(f'duplicate version {key}')
            manifests[key] = doc
            versions[(doc['environment'], doc['id'])].add(str(doc['version']))
        except (ValueError, TypeError, KeyError, SyntaxError, yaml.YAMLError) as exc:
            errors.append(str(exc))
    errors.extend(validate_dependencies(manifests))
    actual_packages = {p.parent for p in (root / 'skills').glob('*/*/*/SKILL.md')}
    manifest_packages = {p.parent for p in (root / 'skills').glob('*/*/*/skill.yaml')}
    if actual_packages != manifest_packages:
        errors.append('Skill package/manifest coverage mismatch')
    index = read_json(root / 'library/source-assets.json')
    inventory = read_json(root / 'docs/inventory/full-source-archive.json')
    rows = index['source_files']
    if rows != inventory['records']:
        errors.append('Archive and Library inventory mismatch')
    actual_sources = {p.relative_to(root).as_posix() for p in (root / 'archive/source').rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    listed = [r['public_path'] for r in rows]
    if set(listed) != actual_sources or len(listed) != len(set(listed)):
        errors.append('Source index and archive files differ')
    if (len(rows) != index['raw_files'] or len({r['original_sha256'] for r in rows}) != index['unique_assets']
            or inventory['raw_python_files'] != len(rows) or inventory['unique_source_digests'] != index['unique_assets']):
        errors.append('Source totals differ from actual records')
    for row in rows:
        try:
            p = resolve_file(root, row['public_path'], root / 'archive/source')
            if hashlib.sha256(p.read_bytes()).hexdigest() != row['public_sha256']:
                raise ValueError(f'Public digest mismatch: {p}')
            if not row.get('license') or row.get('ownership') != 'original':
                raise ValueError(f'Missing source license: {p}')
            if any(ref not in manifests for ref in row['related_skills']):
                raise ValueError(f'Missing related Skill: {p}')
        except ValueError as exc:
            errors.append(str(exc))
    catalog = read_json(root / 'library/catalog.json')
    if catalog['full_source_archive']['raw_files'] != len(rows) or catalog['full_source_archive']['unique_assets'] != index['unique_assets']:
        errors.append('Catalog source summary mismatch')
    infra=read_json(root/'library/infrastructure-assets.json')
    expected_unlinked={r['original_sha256'] for r in rows if not r['related_skills']}
    actual_unlinked=[r['original_sha256'] for r in infra['assets']]
    if set(actual_unlinked) != expected_unlinked or len(actual_unlinked)!=len(expected_unlinked):
        errors.append('Unlinked source index mismatch')
    catalog_keys = [(r['environment'], r['id']) for r in catalog['skills']]
    if set(catalog_keys) != set(versions) or len(catalog_keys) != len(set(catalog_keys)):
        errors.append('Catalog Skill IDs differ from manifests')
    for row in catalog['skills']:
        key = (row['environment'], row['id'])
        recommended = row['recommended_version']
        if set(row['versions']) != versions[key] or recommended not in versions[key]:
            errors.append(f'Catalog version mismatch: {key}')
            continue
        doc = manifests[f'{key[0]}/{key[1]}@{recommended}']
        for k in ('status','entrypoint','level','execution_status','platforms','arm_count','dependencies','skill_dependencies'):
            if row.get(k, []) != doc.get(k, []):
                errors.append(f'Catalog {k} mismatch: {key}')
        expected_package = root/'skills'/key[0]/key[1]/recommended
        expected_paths = {
            'manifest': expected_package/'skill.yaml', 'code': expected_package/doc['entrypoint'].split(':')[0],
            'spec_zh': expected_package/'SKILL.md', 'spec_en': expected_package/'SKILL.en.md',
            'evidence': expected_package/'evidence/validation.json'}
        for k in ('manifest','code','evidence','spec_zh','spec_en'):
            try:
                if resolve_file(root / 'library', row[k], root) != expected_paths[k].resolve():
                    raise ValueError(f'Catalog {k} points to a different package')
            except (KeyError, ValueError) as exc:
                errors.append(f'{key}: {exc}')
    scenes = [yaml.safe_load(p.read_text(encoding='utf-8')) for p in (root / 'scenes').glob('*/*/*/scene.yaml')]
    if {(d['id'], d['version']) for d in scenes} != {(d['id'], d['version']) for d in catalog['scenes']}:
        errors.append('Scene catalog differs from manifests')
    for path in (root / 'scenes').glob('*/*/*/scene.yaml'):
        d=yaml.safe_load(path.read_text(encoding='utf-8'))
        for rel in d.get('replay',{}).get('tracks',[]) + d.get('replay',{}).get('track_data',[]):
            try:
                resolve_file(path.parent,rel,path.parent)
            except ValueError as exc:
                errors.append(str(exc))
        for ref in d.get('related_skills', []):
            if not (root / ref / 'skill.yaml').is_file():
                errors.append(f'{path}: missing related Skill {ref}')
        bundle=d.get('models',{}).get('gripper_bundle')
        if bundle and hashlib.sha256((path.parent/bundle).read_bytes()).hexdigest()!=d['models']['bundle_sha256']:
            errors.append(f'{path}: model bundle checksum mismatch')
    experiences = []
    for path in (root/'experience').rglob('*.md'):
        text=path.read_text(encoding='utf-8')
        if text.startswith('---\n'):
            item=yaml.safe_load(text.split('---',2)[1])
            experiences.append(item['id'])
            if any(ref not in manifests for ref in item['skills']):
                errors.append(f'{path}: missing Skill reference')
            resolve_file(path.parent, item['evidence'], root)
    if set(experiences)!={r['id'] for r in catalog['experience']}:
        errors.append('Experience catalog differs from manifests')
    site=read_json(root/'docs/site/capability-index.json')
    for field in ('skills','scenes','experience'):
        if [row['id'] for row in site[field]] != [public_label(row['id']) for row in catalog[field]]:
            errors.append(f'Site {field} catalog mismatch')
    try:
        checksums = verify_scene_hashes(root)
    except (ValueError, OSError) as exc:
        errors.append(str(exc))
        checksums = 0
    if errors:
        raise ValueError('\n'.join(errors))
    return {'skills':len(versions), 'published_versions':len(manifests), 'source_records':len(rows),
            'unique_source_digests':index['unique_assets'], 'scene_checksums':checksums, 'errors':0}


def main():
    try:
        result = verify_structure()
    except ValueError as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1)
    print(json.dumps(result, ensure_ascii=False, indent=2), flush=True)
    subprocess.run([sys.executable, '-B', str(ROOT/'scripts/scan_privacy.py')], cwd=ROOT, check=True)
    subprocess.run([sys.executable, '-B', str(ROOT/'scripts/verify.py'), '--scope','offline'], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
