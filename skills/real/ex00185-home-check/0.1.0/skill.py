"""Version-pinned access to a public source implementation."""
import importlib
import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'archive/source/85-real-scan/native_home85.py'
PACKAGE_ROOT = ROOT / 'archive/source/85-real-scan'
MODULE = 'native_home85'
ENTRY = 'startcheck'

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
    def invoke(*, guard, bus, r, obs, expected, counts):
        # The archive contains top-level mode switching and homing. Load only
        # startcheck, preserving its assertions even in optimized Python.
        namespace = dict(guard=guard, bus=bus, r=r, obs=obs,
                         expected=expected, counts=counts, __name__=MODULE)
        scope = loader.pinned_definitions(SOURCE, manifest['source']['public_sha256'],
                                          {ENTRY}, namespace)
        return scope[ENTRY]()
    return invoke

def call(*args, **kwargs):
    return load_entrypoint()(*args, **kwargs)
