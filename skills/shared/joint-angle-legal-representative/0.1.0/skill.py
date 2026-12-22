"""Version-pinned access to a public source implementation."""
import importlib
import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'archive/source/table1000-sim/experts/robodojo_tower/tower_cap/legal_joint_representative.py'
PACKAGE_ROOT = ROOT / 'archive/source/table1000-sim'
MODULE = 'table_1000.experts.robodojo_tower.tower_cap.legal_joint_representative'
ENTRY = 'nearest_legal'

def load_entrypoint():
    import yaml
    manifest = yaml.safe_load(Path(__file__).with_name('skill.yaml').read_text(encoding='utf-8'))
    name = '_capsule_shared_loader'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts/capsule_loader.py')
        loader = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loader)
        sys.modules.setdefault(name, loader)
    loader = sys.modules[name]
    if Path(loader.__file__).resolve() != ROOT / 'scripts/capsule_loader.py':
        raise ImportError('Unexpected CapSule loader path')
    return loader.pinned_entrypoint(SOURCE, PACKAGE_ROOT, MODULE, ENTRY, manifest['source']['public_sha256'])

def call(*args, **kwargs):
    return load_entrypoint()(*args, **kwargs)
