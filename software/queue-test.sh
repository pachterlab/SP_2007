#!/bin/sh
# Isolate the final comparison in a disposable source tree.
set -eu
cd "$(dirname "$0")"/..
mkdir -p build/guarded
tar -xzf software/amap.2.0.tar.gz -C build/guarded
cd build/guarded/amap
python3 - <<'PY'
from pathlib import Path
f=Path('MultiSequenceDag.h')
s=f.read_text()
test='if (edge->weight < edges.top()->weight)'
assert s.count(test)==1
s=s.replace(test,'if (edges.empty()) cerr << "last eligible candidate" << endl;\n        if (!edges.empty() && edge->weight < edges.top()->weight)')
f.write_text(s)
PY
make
./amap ../../../reproduction/toy.fa >../observed.fa 2>../notes.txt
diff -u ../../../reproduction/expected.fa ../observed.fa
grep -c 'last eligible candidate' ../notes.txt || true
printf '>one\nM\n>two\nM\n' > ../pair.fa
./amap ../pair.fa >../pair.out 2>../pair.log
grep -q 'last eligible candidate' ../pair.log
diff -u ../pair.fa ../pair.out
echo 'Single-column fixture reached the final comparison.'
