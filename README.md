# AMAP · Multiple alignment by sequence annealing

Ariel S. Schwartz and Lior Pachter, [**Multiple alignment by sequence annealing**](https://doi.org/10.1093/bioinformatics/btl311), *Bioinformatics* **23**, e24–e29 (2007).

[**Reproducibility report (PDF)**](review/AMAP.pdf) · [**AMAP 2.0 source**](software/amap-2.0/) · [**Corrections**](correction/) · [**New mathematical results**](math/) · [Submitted manuscript](manuscript/)

AMAP builds a multiple sequence alignment by successively merging columns. The paper asks how this procedure trades sensitivity against specificity and compares AMAP with six other programs on SABmark.

## What we reproduced

**All 72 AMAP accuracy scores and all six average runtimes in Tables 1 and 2 agree with the published values to one decimal place.** We recovered the group counts from two pivot caches in the March 2006 Excel workbook. Each benchmark condition has 209 Twilight and 425 Superfamily groups. The counts agree between caches, and we could recompute both the group averages and the scores pooled over positions.

| Pooled measure | Without false positives | With false positives |
| --- | --- | --- |
| Alignment metric accuracy | AMAP **59.6%** | AMAPsp **91.4%** |
| Specificity | AMAPsp **78.1%** | AMAPsp **50.3%** |
| Sensitivity | AMAPsn **43.3%** | AMAPsn **35.7%** in print. T-Coffee **41.1%** in the workbook. |

An AMAP setting leads on accuracy and specificity in both conditions. **Five of the six pooled winners agree.** The only change is in sensitivity with false positives. AMAPsn still scores 35.7%, but T-Coffee scores 41.1% in the workbook and 26.7% in Table 2.

[![Pooled sensitivity and specificity with and without false positives. Filled dots show the published values and open circles show the recalculation.](reproduction/comparison.png)](reproduction/comparison.pdf)

Across all nine configurations, 184 of 216 scores and 10 of 18 times agree. The score differences are confined to T-Coffee and ProbCons. In the other benchmark condition, **without** false positives, the [T-Coffee point in the submitted Figure 3](reproduction/AMAP-Figure-3.pdf) agrees with the workbook to within one pixel. The surviving records do not identify the final comparator runs.

The [original C++ program](software/amap-2.0/Amap.cc) builds and passes a short example. The table reproduction uses archived counts and timing records. We did not rerun the full SABmark benchmark or measure the published runtimes on modern hardware.

[Published values](data/journal.csv) · [All 234 comparisons](reproduction/comparison.csv) · [Reproduction instructions](reproduction/) · [Sources and limitations](provenance/)

## What the mathematics establishes

The [corrections](correction/) distinguish expected match count from expected sensitivity and clarify which setting led on specificity. The comparisons against fixed reference alignments are unaffected by the mathematical distinction.

The [new note, *What does sequence annealing optimize?*](math/theorem.pdf), proves that one run of the ideal dynamic ratio rule yields an optimal cut of its own merge forest for every gap factor. It also gives a counterexample to global optimality and a sharp bound on the loss in expected sensitivity. These results were derived in the retrospective analysis and are separate from the 2007 paper.

## Run the checks

From the repository root, with Python 3.9 or later, Make, tar and a C++ compiler available as `g++`, run

```sh
make check
```

For the tables and mathematical examples alone, the Python standard library suffices.

```sh
python3 reproduction/check.py
python3 math/verify.py
```

The repository includes the [derived counts](data/), [workbook parser](reproduction/extract.py), [original distribution](software/amap.2.0.tar.gz), [source and tests](software/) and [proofs with exact checks](math/). See the [instructions](reproduction/) for regenerating the figures and PDFs. The retrospective analysis was prepared with Codex for a coauthor of the paper.
