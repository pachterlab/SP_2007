# AMAP 2.0

[Browse the original C++ source](amap-2.0/) · [April 2006 archive](amap.2.0.tar.gz) · [Original README](amap-2.0/README) · [ProbCons notice](amap-2.0/PROBCONS.README)

The source tree is an exact extraction of the archive. The original version and its notices are preserved. To compile and compare the small example on a Unix-like system with Make and `g++`, run these commands from the repository root.

```sh
sh software/test.sh
sh software/queue-test.sh
```

The first script compares the extracted tree with the browsable copy, compiles in `build/amap` and checks the output against [expected.fa](../reproduction/expected.fa). It uses three artificial sequences. The second script instruments a disposable copy to check for an empty priority queue at [MultiSequenceDag.h, line 745](amap-2.0/MultiSequenceDag.h#L745). It also checks that the guarded copy gives the same result on the first example.

To use the built program directly, run `build/amap/amap reproduction/toy.fa`. The [reproduction scripts](../reproduction/) perform a separate calculation using archived SABmark counts. The preserved version is contemporaneous with the paper. We cannot establish that it is the exact build used for every published run.
