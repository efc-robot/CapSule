import importlib.util
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]


def call(runtime_dir, *, source_root, expected_serial):
    """Bind the locally configured client to its existing session."""
    if not expected_serial or expected_serial.startswith('CONFIGURE_'):
        raise ValueError('Set the local expected device identity')
    source_root = Path(source_root).resolve(strict=True)
    manifest = yaml.safe_load(Path(__file__).with_name('skill.yaml').read_text())
    name = '_capsule_shared_loader'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts/capsule_loader.py')
        loader = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loader)
        sys.modules.setdefault(name, loader)
    loader = sys.modules[name]
    if Path(loader.__file__).resolve() != ROOT / 'scripts/capsule_loader.py':
        raise ImportError('Unexpected CapSule loader path')
    with loader.pinned_module(source_root / 'sdk65_sol_client.py', source_root,
                              'sdk65_sol_client', manifest['source']['public_sha256']) as client:
        if client.SERIAL != expected_serial:
            raise RuntimeError('Owner client configured identity mismatch')
        return client.SolClient(Path(runtime_dir))
