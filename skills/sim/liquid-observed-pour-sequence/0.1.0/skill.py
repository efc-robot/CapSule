"""Version-pinned access to a public source implementation."""
import importlib
import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'archive/source/85-sim-pour/liquid_semantic_skill.py'
PACKAGE_ROOT = ROOT / 'archive/source/85-sim-pour'
MODULE = 'liquid_semantic_skill'
ENTRY = 'run'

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
    host_modules = ROOT / 'archive/source/table1000-sim/experts/robodojo_tower'
    def invoke(*args, **kwargs):
        # Keep the archived entry checks active under -O. The motion adapter
        # still requires an actual caller-provided environment and emitter.
        with loader.pinned_module(SOURCE, PACKAGE_ROOT, MODULE, manifest['source']['public_sha256'],
                                  import_roots=(host_modules,), optimize=0) as module:
            return module.run(*args, **kwargs)
    return invoke

def call(*args, **kwargs):
    return load_entrypoint()(*args, **kwargs)
