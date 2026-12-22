"""Version-pinned access to a public source implementation."""
import importlib
import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'archive/source/85-real-scan/whole85.py'
PACKAGE_ROOT = ROOT / 'archive/source/85-real-scan'
MODULE = 'whole85'
ENTRY = 'run_approach'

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
    interpolator = ROOT / 'archive/source/65-real/sdk65_lean.py'
    def invoke(*args, **kwargs):
        loader.verified_source(interpolator, manifest['source']['interpolator_sha256'])
        with loader.pinned_module(SOURCE, PACKAGE_ROOT, MODULE, manifest['source']['public_sha256']) as module:
            module.legacy = interpolator
            return module.run_approach(*args, **kwargs)
    return invoke

def call(*args, **kwargs):
    return load_entrypoint()(*args, **kwargs)
