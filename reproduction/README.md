# Recomputing the AMAP results

[Journal tables](../data/journal.csv) · [All 234 comparisons](comparison.csv) · [Tested output](results.txt) · [Figure 3 check](AMAP-Figure-3.pdf) · [Review](../review/)

Run commands from the repository root. Use Python 3.9 or later with assertions enabled. The counts in this repository are sufficient to check the tables. No external download is required.

```sh
python3 reproduction/check.py
python3 math/verify.py
```

`make check` also builds and tests the [C++ distribution](../software/) and compares the output of the Python checks with the stored results. `make verify` checks the recorded SHA-256 digests of the repository files. Run it before regenerating PDFs, whose metadata and fonts can vary by system.

## Reconstructing the tables

[groups.csv.gz](../data/groups.csv.gz) holds 11,412 rows from the March 2006 workbook. We retained the direction with `program2` equal to `reference`. The identifiers for the nine configurations appear in [check.py](check.py). Each condition has 634 groups. `twi` and `sup` denote the Twilight and Superfamily sets. Names ending in `_fp` indicate added false positives.

| Field | Meaning |
| --- | --- |
| `hH1`, `hH2` | Predicted and reference pair counts |
| `hH12` | Shared pairs |
| `hID12` | Shared gap assignments |
| `n+m` | Total residue weight across sequence pairs |
| `seconds` | Original timing record from cache 0004 |

Sensitivity is `hH12/hH2`, specificity is `hH12/hH1`, and AMA is `(2*hH12+hID12)/(n+m)`. The workbook assigns one to a fraction with an empty denominator. Scores are computed as means of group ratios for each subset and their union, and as ratios of sums for pooled scores. We compare each with the [published values](../data/journal.csv) to the precision printed. The final column of [comparison.csv](comparison.csv) marks agreement.

## Checking the submitted Figure 3

[figure3-counts.csv.gz](../data/figure3-counts.csv.gz) contains the 36,772 group comparisons without false positives for 52 AMAP configurations and six other methods. [figure3.py](figure3.py) verifies the nine shared configurations against the table data, computes [pooled scores](pooled.csv) and locates the black T-Coffee square by its connected pixels. The program derives the axis calibration from tick marks and saves the [coordinates and distances](figure3.txt). The [original bitmap](submitted-figure3.png) comes from the submitted Figure 3, named `Figure2.eps` in the author source. Its decoded grayscale hash also matches the bitmap extracted with `pdfimages` from page 5 of the submitted PDF.

To redraw both figures, install the optional Python packages and use Make. The report and mathematical note use pdfLaTeX with standard TeX Live packages. `make notes` also works directly with the committed figures.

```sh
python3 -m pip install -r reproduction/requirements.txt
make figures
make notes
```

To render the submitted artwork independently with Ghostscript, run

```sh
mkdir -p build
gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -dEPSCrop -r72 -sOutputFile=build/figure3.png manuscript/Figure2.eps
```

## Optional extraction from the original workbook

The 58 MB workbook is held in the author archive. [extract.py](extract.py) targets the field layout and SHA-256 digest of that specific file. It reads the two Excel pivot caches and checks all selected counts for equality. Given the workbook and `xlrd` 2.x, extract into a separate directory with

```sh
python3 reproduction/extract.py /path/to/SABmark_results.xls build/extracted
```

Compare the decompressed CSV files, as gzip encodings vary. See [source hashes](../provenance/sources.csv) and [coverage](../provenance/README.md). The submitted article can be typeset separately with `sh manuscript/build.sh`.
