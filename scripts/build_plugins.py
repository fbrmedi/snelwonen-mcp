#!/usr/bin/env python3
"""Build deterministic upload ZIPs from committed plugin source."""
import hashlib
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = '1.0.0'


def build():
    output = ROOT / 'dist'
    output.mkdir(exist_ok=True)
    for platform in ['openai', 'claude']:
        prefix = f'plugins/{platform}/snelwonen/'
        names = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', 'HEAD', '--', prefix], cwd=ROOT, text=True).splitlines()
        if not names:
            raise RuntimeError(f'Commit the {platform} plugin files before building')
        path = output / f'snelwonen-{platform}-{VERSION}.zip'
        with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name in sorted(names):
                content = subprocess.check_output(['git', 'show', f'HEAD:{name}'], cwd=ROOT)
                info = zipfile.ZipInfo(name.removeprefix(prefix), (2026, 12, 14, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, content)
        print(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}')


if __name__ == '__main__':
    build()
