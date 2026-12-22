"""Load a pinned source snapshot in a scoped import context.

Historical sources can depend on sibling or canonical package imports. Those
aliases exist only during the call; any displaced modules are restored.
"""
from contextlib import contextmanager
import hashlib
import importlib
import importlib.util
from pathlib import Path
import sys
from threading import RLock

_LOCK = RLock()


def _matches(name, roots):
    return name.partition('.')[0] in roots


@contextmanager
def pinned_module(source, package_root, module_name, digest):
    source, package_root = Path(source).resolve(strict=True), Path(package_root).resolve(strict=True)
    if not source.is_relative_to(package_root):
        raise ValueError('Source escapes declared package root')
    content = source.read_bytes()
    if hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(f'Public source digest mismatch: {source.name}')
    unique_name = '_capsule_' + hashlib.sha256(str(source).encode() + digest.encode()).hexdigest()[:24]
    # Canonical table_1000 imports are needed by the existing archived package.
    roots = {p.stem for p in package_root.iterdir() if p.suffix == '.py' or p.is_dir()}
    roots.update((module_name.partition('.')[0], unique_name))
    with _LOCK:
        old_path = sys.path[:]
        old_bytecode = sys.dont_write_bytecode
        def local_module(name, module):
            file = getattr(module, '__file__', None)
            return _matches(name, roots) or (file and Path(file).resolve().is_relative_to(package_root))

        original = {k: v for k, v in sys.modules.items() if local_module(k, v)}
        try:
            for k in original:
                del sys.modules[k]
            sys.dont_write_bytecode = True
            sys.path.insert(0, str(package_root))
            if module_name.startswith('table_1000.'):
                canonical = 'table_1000'
                spec = importlib.util.spec_from_file_location(canonical, package_root / '__init__.py',
                                                              submodule_search_locations=[str(package_root)])
                package = importlib.util.module_from_spec(spec)
                sys.modules[canonical] = package
                spec.loader.exec_module(package)
            # Resolve the parent for both canonical and native package imports.
            if '.' in module_name:
                parent = module_name.rpartition('.')[0]
                importlib.import_module(parent)
            is_package = source.name == '__init__.py'
            # A package needs its canonical temporary name for relative child imports.
            # Ordinary modules receive an isolated name within their actual parent.
            parent = module_name.rpartition('.')[0]
            spec_name = module_name if is_package else (parent + '.' + unique_name if parent else unique_name)
            spec = importlib.util.spec_from_file_location(spec_name, source,
                        submodule_search_locations=[str(source.parent)] if is_package else None)
            module = importlib.util.module_from_spec(spec)
            sys.modules[spec_name] = module
            sys.modules[unique_name] = module
            sys.modules[module_name] = module
            exec(compile(content, str(source), 'exec'), module.__dict__)
            yield module
        finally:
            sys.path[:] = old_path
            sys.dont_write_bytecode = old_bytecode
            for name in list(sys.modules):
                if local_module(name, sys.modules[name]):
                    del sys.modules[name]
            sys.modules.update(original)


def pinned_entrypoint(source, package_root, module_name, entry, digest):
    """Return an entry callable that loads and invokes the pinned module."""
    def invoke(*args, **kwargs):
        with pinned_module(source, package_root, module_name, digest) as module:
            return getattr(module, entry)(*args, **kwargs)
    return invoke
