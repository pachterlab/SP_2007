"""Check the archived distribution and all 16 browsable source files."""
from hashlib import sha256
from pathlib import Path
import tarfile

here = Path(__file__).resolve().parent
archive = here/'amap.2.0.tar.gz'
source = here/'amap-2.0'
if sha256(archive.read_bytes()).hexdigest() != '3930c4b5d149f01277bc6de2339c5f058d7d2ca36f69f328f1dac2f1a4b5ba92':
    raise SystemExit('AMAP archive differs from the 2006 distribution.')
with tarfile.open(archive,'r:gz') as tar:
    names = tar.getnames()
    if len(names) != 16 or set(names) != {'amap/'+f.name for f in source.iterdir() if f.is_file()}:
        raise SystemExit('Unexpected source file list.')
    for name in names:
        if tar.extractfile(name).read() != (source/Path(name).name).read_bytes():
            raise SystemExit(f'Different contents: {name}')
print('16 AMAP source files match the original archive byte for byte.')
