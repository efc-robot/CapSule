"""Regenerate the searchable library from immutable skill manifests and the source inventory."""
from collections import Counter, defaultdict
from pathlib import Path
import ast
import hashlib
import json
import re
import yaml

if __package__:
    from .asset_registry import build_registry, recommendations, render_registry
else:
    from asset_registry import build_registry, recommendations, render_registry

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / 'library'


def save(path, value):
    path.write_text(value.rstrip() + '\n', encoding='utf-8', newline='\n')


def data(path):
    return json.loads(path.read_text(encoding='utf-8'))


def emit(path, value):
    save(path, json.dumps(value, ensure_ascii=False, indent=2))


def cell(s):
    return str(s).replace('|', '&#124;').replace('\n', ' ')


def link(path, label):
    return f'[{cell(label)}]({path})'


def public_label(value):
    return re.sub(r'(?i)ex001(?:-| )?(?:65|85)(?: 号)?(?=-| |$)', lambda m: m[0][:5], value)


def main():
    catalog = dict(project=data(LIBRARY / 'catalog.json')['project'])
    versions = defaultdict(list)
    for path in sorted((ROOT / 'skills').glob('*/*/*/skill.yaml')):
        doc = yaml.safe_load(path.read_text(encoding='utf-8'))
        env, skill, version, _ = path.relative_to(ROOT / 'skills').parts
        if (env, skill, version) != (doc['environment'], doc['id'], str(doc['version'])):
            raise ValueError(f'Manifest path mismatch: {path}')
        versions[env, skill].append((path, doc))
    pins = recommendations(ROOT, versions)
    manifests = {}
    source_skill = defaultdict(set)
    counts = {env: dict.fromkeys((f'L{i}' for i in range(5)), 0) for env in ('sim', 'real', 'shared')}
    source_records = data(ROOT / 'docs/inventory/full-source-archive.json')['records']
    by_digest = defaultdict(list)
    by_path = defaultdict(list)
    for row in source_records:
        by_path[row['public_path']].append({k: row[k] for k in ('root','path','original_sha256')})
        by_digest[row['public_sha256']].append(row['original_sha256'])
    skills = []
    for (env, sid), group in sorted(versions.items()):
        pin = pins[env, sid]
        group.sort(key=lambda item: tuple(map(int, item[0].parent.name.split('.'))))
        path, doc = next((p, d) for p, d in group if p.parent.name == pin['version'])
        for package, m in group:
            version_key = f'{env}/{sid}@{package.parent.name}'
            manifests[version_key] = m
            origin = m.get('source') or {}
            if isinstance(origin, dict) and origin.get('archive_path'):
                source_skill[origin['archive_path']].add(version_key)
                source_skill[origin['archive_path'].removeprefix('archive/source/')].add(version_key)
                if origin.get('public_sha256'):
                    for original in by_digest[origin['public_sha256']]:
                        source_skill[original].add(version_key)
            for py in package.parent.rglob('*.py'):
                digest = hashlib.sha256(py.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
                for original in by_digest[digest]:
                    source_skill[original].add(version_key)
        version = path.parent.name
        counts[env][doc['level']] += 1
        entry = doc.get('entrypoint')
        code = path.with_name(entry.split(':')[0]) if entry else path.with_name('skill.py')
        record = dict(id=sid, environment=env, level=doc['level'], recommended_version=version,
                      status=doc['status'], runtime_verified=bool(doc.get('runtime_verified', doc['status'] == 'verified')),
                      manifest_license=doc['license'], ownership=doc.get('ownership', 'original'), execution_status=doc['execution_status'], arm_count=doc.get('arm_count'), source_origin=doc.get('source', {}).get('origin', 'see source manifest'),

                      description=doc['description_en'], description_zh=doc['description_zh'],
                      entrypoint=entry, manifest='../'+path.relative_to(ROOT).as_posix(),
                      route=doc.get('route','existing'), dependencies=doc.get('dependencies', []), skill_dependencies=doc.get('skill_dependencies', []), source=doc.get('source', {}), inputs=doc.get('inputs', []), preconditions=doc.get('preconditions', []), postconditions=doc.get('postconditions', []), limitations=doc.get('limitations', []),
                      verification=doc.get('verification','existing-record'), platforms=doc.get('platforms',[]),
                      spec_zh='../'+path.with_name('SKILL.md').relative_to(ROOT).as_posix() if path.with_name('SKILL.md').is_file() else None,
                      spec_en='../'+path.with_name('SKILL.en.md').relative_to(ROOT).as_posix() if path.with_name('SKILL.en.md').is_file() else None,
                      versions=[p.parent.name for p,d in group],
                      hosts=[dict(platform=platform, level=doc['level'], entrypoint=entry, dependencies=doc.get('dependencies', []), skill_dependencies=doc.get('skill_dependencies', []), preconditions=doc.get('preconditions', []), postconditions=doc.get('postconditions', []), limitations=doc.get('limitations', []), evidence=doc.get('evidence', [])) for platform in doc.get('platforms', [])])
        for name, candidate in [('code',code),('spec_zh',path.with_name('SKILL.md')),('spec_en',path.with_name('SKILL.en.md')),('demo',path.with_name('example.py')),('evidence',path.parent/'evidence/validation.json')]:
            if candidate.is_file(): record[name]='../'+candidate.relative_to(ROOT).as_posix()
        record['capabilities'] = list(doc.get('capabilities', []))
        record['selection'] = pin
        skills.append(record)
    summary = Counter()
    digest_refs = defaultdict(set)
    for row in source_records:
        digest_refs[row['original_sha256']].update(source_skill[row['root'] + '/' + row['path']])
        digest_refs[row['original_sha256']].update(source_skill[row['public_path']])
        digest_refs[row['original_sha256']].update(source_skill[row['original_sha256']])
    for row in source_records:
        p = ROOT / row['public_path']
        content = p.read_bytes()
        if hashlib.sha256(content).hexdigest() != row['public_sha256']:
            raise ValueError(f'Source digest mismatch: {p}')
        row['asset_id'] = 'src-' + row['original_sha256'][:16]
        row['environment'] = 'sim' if 'sim' in row['root'] else 'real'
        row['related_skills'] = sorted(digest_refs[row['original_sha256']])
        row['related_skill_ids'] = sorted({skill.split('@')[0].split('/', 1)[1] for skill in row['related_skills']})
        row['usage'] = 'see-skill' if row['related_skills'] else 'archive-only'
        row['verification'] = 'source-indexed'
        row.setdefault('license', 'PolyForm-Noncommercial-1.0.0' if p.suffix == '.py' else 'CC-BY-NC-4.0')
        row.setdefault('declared_license', row['license'])
        row.setdefault('ownership', 'original')
        row['summary'] = p.stem
        row['sha256'] = row['public_sha256']
        row['original_version'] = Path(row['path']).stem
        row['entrypoint'] = 'see Skill manifest' if row['related_skills'] else 'source-only; not independently callable'
        row['adaptation'] = 'inspect imports, platform, and task preconditions'
        row['dependency_sources'] = []
        if p.suffix == '.py':
            try:
                tree = ast.parse(content)
            except SyntaxError:
                row['verification'] = 'historical-syntax-error'
            else:
                row['verification'] = 'syntax-checked'
                doc = ast.get_docstring(tree)
                row['summary'] = (doc.splitlines()[0] if doc else p.stem)[:180]
                row['imports'] = sorted({n.module or ('.'*n.level) for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} | {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names})
                row['dependency_sources'] = row['imports']
        row['original_source_records'] = by_path[row['public_path']]
        summary[row['publication']] += 1
    totals = dict(raw_files=len(source_records), unique_assets=len(digest_refs), duplicate_file_count=len(source_records)-len(digest_refs),
                  source_snapshot=sum(row['publication'] != 'local-original' for row in source_records), redacted_for_publication=sum(row['publication'] == 'parameterize-site-config' for row in source_records), local_only=sum(row['publication'] == 'local-original' for row in source_records), source_formats=dict(Counter(Path(row['public_path']).suffix.lower() or '[no extension]' for row in source_records)), direct_source_links=sum(bool(v) for v in digest_refs.values()), publication=dict(summary))
    emit(LIBRARY/'source-assets.json',dict(schema=3,**totals,source_files=source_records))
    emit(ROOT/'docs/inventory/full-source-archive.json',dict(schema=3, purpose='Full public source inventory. A file is not automatically a Skill.',raw_python_files=totals['raw_files'],unique_source_digests=totals['unique_assets'],duplicate_file_count=totals['duplicate_file_count'],records=source_records))
    for en in (False,True):
        other = 'source-assets.md' if en else 'source-assets.en.md'
        lines = ['# Source asset library' if en else '# 源码与实验资产目录','',link(other,'中文' if en else 'English'),
                 (f"{totals['raw_files']} source records, {totals['unique_assets']} unique original digests. See the JSON for imports, public and original hashes, and usage status." if en else f"收录 {totals['raw_files']} 份来源记录，按原件摘要去重后为 {totals['unique_assets']} 个实现。JSON 包含依赖导入、原件与公开版摘要及调用条件。"),'',link('source-assets.json','Machine-readable index' if en else '机器可读索引'),
                 '| Asset | Source | Publication | License | Related Skill versions |' if en else '| 资产 | 源码 | 公开状态 | 许可 | 关联 Skill 版本 |','| --- | --- | --- | --- | --- |']
        for r in source_records:
            refs = []
            for ref in r['related_skills']:
                k, ver = ref.split('@'); refs.append(link('../skills/'+k+'/'+ver+'/skill.yaml',ref))
            lines.append(f"| {r['asset_id']} | {link('../'+r['public_path'],r['root']+'/'+r['path'])} | {r['publication']} | {r['license']} | {' · '.join(refs)} |")
        save(LIBRARY/('source-assets.en.md' if en else 'source-assets.md'),'\n'.join(lines))
        lines = ['# Skill Library' if en else '# Skill 能力目录','',link('skills.md' if en else 'skills.en.md','中文' if en else 'English'),
                 '| Skill | Environment | Level | Recommended | Status | Execution | Scope | Spec | Code |' if en else '| Skill | 环境 | 层级 | 推荐版本 | 状态 | 执行边界 | 作用 | 说明 | 源码 |','| --- | --- | --- | --- | --- | --- | --- | --- | --- |']
        for row in skills:
            spec = row.get('spec_en' if en else 'spec_zh',row['manifest'])
            lines.append(f"| {row['id']} | {row['environment']} | {row['level']} | {row['recommended_version']} | {row['status']} | {row['execution_status']} | {cell(row['description' if en else 'description_zh'])} | {link(spec,'Spec' if en else '说明')} | {link(row.get('code',row['manifest']),'Code' if en else '源码')} |")
        save(LIBRARY/('skills.en.md' if en else 'skills.md'),'\n'.join(lines))
    scenes = []
    for manifest in sorted((ROOT / 'scenes').glob('*/*/*/scene.yaml')):
        doc = yaml.safe_load(manifest.read_text(encoding='utf-8'))
        scenes.append(dict(doc, entry='../' + manifest.with_name('SCENE.md').relative_to(ROOT).as_posix(),
                           entry_en='../' + manifest.with_name('SCENE.en.md').relative_to(ROOT).as_posix(),
                           manifest='../' + manifest.relative_to(ROOT).as_posix()))
    experiences = []
    for path in sorted((ROOT / 'experience').rglob('*.md')):
        text = path.read_text(encoding='utf-8')
        if not text.startswith('---\n'):
            continue
        doc = yaml.safe_load(text.split('---', 2)[1])
        experiences.append(dict(doc, entry='../' + path.relative_to(ROOT).as_posix(),
                                entry_en='../' + path.with_name(path.stem + '.en.md').relative_to(ROOT).as_posix()))
    for kind, rows in [('scenes', scenes), ('experience', experiences)]:
        for en in (False, True):
            lines = ['# ' + (kind.title() if en else ('场景目录' if kind == 'scenes' else '经验目录')), '',
                     link(kind + ('.md' if en else '.en.md'), '中文' if en else 'English'), '',
                     '| ID | Version | Status | Entry |', '| --- | --- | --- | --- | --- |']
            for row in rows:
                entry = row['entry_en' if en else 'entry']
                lines.append(f"| {row['id']} | {row.get('version', '—')} | {row['status']} | {link(entry, row['title' if en else 'title_zh'])} |")
            save(LIBRARY / (kind + ('.en.md' if en else '.md')), '\n'.join(lines))
    categories = {row['id'] for row in data(LIBRARY / 'infrastructure-assets.json')['taxonomy']}
    registry = build_registry(ROOT, skills, manifests, scenes, categories)
    for english in (False, True):
        filename = 'capabilities.en.md' if english else 'capabilities.md'
        save(LIBRARY / filename, render_registry(registry, skills, english))
    catalog.update(schema_version=5, **registry, skills=skills, scenes=scenes, experience=experiences, skill_counts=counts,
                   full_source_archive=dict(**totals, index='source-assets.json'))
    emit(LIBRARY/'catalog.json',catalog)

    def github(path):
        return 'https://github.com/efc-robot/CapSule/blob/main/' + path.removeprefix('../')

    site_skills = []
    for skill in skills:
        site_skills.append(dict(id=skill['id'], capabilities=skill['capabilities'], domains=skill['domains'], environment=skill['environment'], level=skill['level'],
                                version=skill['recommended_version'], status=skill['status'],
                                runtime_verified=skill['runtime_verified'], platforms=skill['platforms'],
                                arm_count=skill['arm_count'], execution_status=skill['execution_status'],
                                nameZh=skill['description_zh'], nameEn=skill['description'],
                                descZh=skill['description_zh'], descEn=skill['description'],
                                spec=github(skill['spec_zh']), specEn=github(skill['spec_en']),
                                manifest=github(skill['manifest']), code=github(skill['code']),
                                evidence=github(skill['evidence']),
                                archive=github(skill['source'].get('archive_path', 'library/source-assets.md'))))
    def site_assets(rows):
        return [dict(id=r['id'], version=r.get('version', '—'), status=r['status'],
                     nameZh=r['title_zh'], nameEn=r['title'],
                     href=github(r['entry']), hrefEn=github(r['entry_en'])) for r in rows]
    # Public labels omit individual hardware numbers. Keep repository links resolvable.
    def public_view(value):
        if isinstance(value, list):
            return [public_view(v) for v in value]
        if isinstance(value, dict):
            return {k: public_view(v) for k, v in value.items()
                    if k not in ('source_sha256', 'intervention', 'artifact', 'owner', 'skills', 'sources', 'related')}
        if not isinstance(value, str) or value.startswith('https://'):
            return value
        return public_label(value)

    website = dict(schema_version=3, skills=site_skills, domains=registry['domains'],
         embodiments=registry['embodiments'], variants=registry['variants'], observations=registry['observations'],
         scenes=site_assets(scenes), experience=site_assets(experiences), counts=counts, source=totals)
    emit(ROOT/'docs/site/capability-index.json', {key: public_view(value) for key, value in website.items()})

    target_path = ROOT / 'docs/inventory/unavailable-level-targets.json'
    if target_path.is_file():
        targets = data(target_path)['level_targets']
        emit(target_path, dict(count=len(targets), skills_counted=0, level_targets=targets))
    print(json.dumps({'skills':len(skills),'levels':counts,'source':totals},ensure_ascii=False))

if __name__ == '__main__':
    main()
