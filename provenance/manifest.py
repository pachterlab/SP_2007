"""Verify the committed file hashes, or regenerate with --write after staging files."""
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
manifest = 'provenance/manifest.csv'


def digest(name):
    data = (root/name).read_bytes()
    return name, str(len(data)), sha256(data).hexdigest()


if sys.argv[1:] == ['--write']:
    paths = subprocess.check_output(['git','ls-files','-z'], cwd=root).decode().split('\0')
    with (root/manifest).open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['file','bytes','sha256'])
        out.writerows(digest(name) for name in sorted(paths) if name and name != manifest)
elif sys.argv[1:]:
    raise SystemExit('Usage: python3 provenance/manifest.py [--write]')
else:
    with (root/manifest).open(newline='') as f:
        records = list(csv.reader(f))[1:]
    for name, size, expected in records:
        if digest(name) != (name, size, expected):
            raise SystemExit(f'File differs from manifest: {name}')
    print(f'{len(records)} file hashes verified.')
