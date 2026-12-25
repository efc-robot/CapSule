"""Check publishable files and model bundles for site-specific identifiers."""
import ipaddress
import re
import subprocess
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = {'.py', '.json', '.yaml', '.yml', '.md', '.txt', '.xml', '.svg', '.html', '.urdf'}
PATTERNS = {
    'site hostname': re.compile(r'(?i)\bxr[-_]ex001[-_]\d+\b'),
    'private absolute path': re.compile(r'(?<![\w./-])/(?:home|Users|mnt|shared)/[^\s"\'<>]+'),
    'RFC1918 address': re.compile(r'(?<![\d.])(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})(?![\d.])'),
    'key signature': re.compile(r'-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{15,})\b'),
    'credential literal': re.compile(r'''(?i)\b(?:password|passwd|api[_-]?key|access[_-]?token|secret[_-]?key|client[_-]?secret|auth[_-]?token)\s*[:=]\s*["']([^"'\n]{3,})["']'''),
    'boot identifier': re.compile(r'''(?i)["']?boot_id["']?\s*:\s*["'][0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}["']'''),
    'device identity literal': re.compile(r'''(?im)^\s*(?:HOST|SERIAL|SN65|SN85|ROBOT_HOST|DEVICE_SN)\s*=\s*["']([^"'\n]+)["']'''),
    'literal UUID fingerprint': re.compile(r'(?i)(?<![a-f0-9])[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}(?![a-f0-9])'),
    'hardware MAC': re.compile(r'(?i)(?<![0-9a-f:])(?:[0-9a-f]{2}:){5}[0-9a-f]{2}(?![0-9a-f:])'),
}


def scan_text(name, text):
    errors = []
    for label, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            if label == 'RFC1918 address':
                try:
                    if not ipaddress.ip_address(match.group()).is_private:
                        continue
                except ValueError:
                    continue
            if label == 'device identity literal' and match.group(1) == 'SN' and Path(name).as_posix().endswith('tests/test_session.py'):
                continue  # Mock serial in the archived unit fixture.
            if label in ('credential literal','device identity literal') and (match.group(1).lower().startswith(('configure_', 'example_', 'test_', 'fake', 'dummy')) or match.group(1) in ('localhost','127.0.0.1','wrong')):
                continue
            errors.append(f'{name}:{text.count(chr(10), 0, match.start()) + 1}: {label}')
    return errors


def main():
    raw = subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=ROOT)
    paths = sorted({ROOT / x.decode() for x in raw.split(b'\0') if x})
    errors = []
    for path in paths:
        if not path.is_file():
            continue
        name = path.relative_to(ROOT)
        if path.suffix.lower() in TEXT or path.name in ('LICENSE', 'NOTICE'):
            errors.extend(scan_text(name, path.read_text(encoding='utf-8')))
        if path.suffix == '.tgz':
            with tarfile.open(path) as bundle:
                for member in bundle.getmembers():
                    if not member.isfile() or Path(member.name).suffix not in TEXT:
                        continue
                    value = bundle.extractfile(member).read().decode('utf-8')
                    location = f'{name}!{member.name}'
                    errors.extend(scan_text(location, value))
                    if member.name.endswith('.urdf'):
                        for mesh in ET.fromstring(value).iter('mesh'):
                            if Path(mesh.attrib['filename']).is_absolute():
                                errors.append(f'{location}: absolute URDF mesh')
    if errors:
        print('\n'.join(errors))
        raise SystemExit(1)
    print('Privacy scan passed')


if __name__ == '__main__':
    main()
