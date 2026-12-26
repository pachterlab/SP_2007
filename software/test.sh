#!/bin/sh
set -eu
cd "$(dirname "$0")"/..
python3 software/check-source.py
mkdir -p build
tar -xzf software/amap.2.0.tar.gz -C build
make -C build/amap
build/amap/amap reproduction/toy.fa > build/observed.fa
diff -u reproduction/expected.fa build/observed.fa
