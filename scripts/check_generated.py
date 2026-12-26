"""Check Python syntax and generator idempotence against the working checkout."""
import argparse
import ast
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
GENERATED = [
    'library/capabilities.md', 'library/capabilities.en.md',
    'library/catalog.json', 'library/source-assets.json', 'library/source-assets.md',
    'library/source-assets.en.md', 'library/skills.md', 'library/skills.en.md',
    'library/scenes.md', 'library/scenes.en.md', 'library/experience.md', 'library/experience.en.md',
    'library/infrastructure-assets.json', 'library/infrastructure-assets.md',
    'library/infrastructure-assets.en.md', 'docs/inventory/full-source-archive.json',
    'docs/inventory/unavailable-level-targets.json', 'docs/site/capability-index.json',
    'library/usage-index.json', 'library/skill-versions.md', 'library/skill-versions.en.md',
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Keep generated files after a successful build')
    args = parser.parse_args()
    files = subprocess.check_output(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=ROOT)
    count = 0
    for name in set(files.split(b'\0')):
        path=ROOT / name.decode()
        if path.suffix=='.py' and path.is_file():
            ast.parse(path.read_bytes(), filename=str(path))
            count += 1
    before={path: (ROOT/path).read_bytes() for path in GENERATED}
    keep = False
    try:
        for script in ('build_library.py','build_source_categories.py','build_usage_index.py'):
            subprocess.run([sys.executable,'-B',str(ROOT/'scripts'/script)], cwd=ROOT, check=True)
        changed=[path for path in GENERATED if (ROOT/path).read_bytes()!=before[path]]
        if changed and not args.write:
            raise ValueError('Generated files stale: '+', '.join(changed))
        keep = args.write
    finally:
        # Preserve the caller's workspace even on a failed consistency check.
        if not keep:
            for path, data in before.items():
                if (ROOT/path).read_bytes()!=data:
                    (ROOT/path).write_bytes(data)
    print(f'{count} Python files parse; generated files consistent')


if __name__=='__main__':
    main()
