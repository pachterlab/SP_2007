#!/bin/sh
set -eu
cd "$(dirname "$0")"/..
mkdir -p build/manuscript
cp -R manuscript/. build/manuscript/
cd build/manuscript
for pass in 1 2 3; do latex -no-shell-escape -interaction=nonstopmode -halt-on-error sequence_annealing.tex; done
dvipdfmx sequence_annealing.dvi
