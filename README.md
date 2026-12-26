# AMAP

Ariel S. Schwartz and Lior Pachter, [**Multiple alignment by sequence annealing**](https://doi.org/10.1093/bioinformatics/btl311), *Bioinformatics 23, e24–e29 (2007)*.

[Publisher](https://academic.oup.com/bioinformatics/article/23/2/e24/202846) · [Journal-layout copy](https://citeseerx.ist.psu.edu/document?doi=0b7a66134d0a6a4264421ae28d2f72a895ab79a5&repid=rep1&type=pdf) · [Manuscript](manuscript/) · [Data](data/) · [Software](software/) · [Provenance](provenance/)

AMAP builds a multiple alignment by merging columns. The paper compares sensitivity, specificity and alignment metric accuracy on SABmark, with and without false positives.

[Proposed corrections](correction/README.md) · [Full review](review/README.md) · [Illustrated PDF](review/AMAP.pdf)

## What the archive shows

The archived counts reproduce every AMAP score in the two tables. They also expose differences for two comparator programs. Separately, an equation in the paper optimizes an expected count that need not give the highest expected sensitivity.

[![Pooled scores by method. A difference between the workbook and the article can reflect different versions or runs.](reproduction/comparison.png)](reproduction/comparison.pdf)

[Journal tables](data/journal.csv) · [Cell-by-cell comparison](reproduction/comparison.csv) · [Group counts](data/groups.csv.gz) · [Workbook extraction](reproduction/extract.py)

## Reproduce the checks

Run `python3 reproduction/check.py` from a clean checkout. This uses Python 3.9 or later and the standard library. To redraw the figure, use `python3 reproduction/plot.py` with Matplotlib 3.9 or later. See the [reproduction notes](reproduction/) and [tested output](reproduction/results.txt).

The cached counts allow rescoring but do not regenerate alignments. The official DOI record, a journal-layout copy and the earlier submission were distinguished. The submission differs in several cells. No original T-Coffee command log or complete SABmark run history was recovered.

This private reconstruction was assembled in December 2026. Publication dates, recovered source versions and the dates of the new analyses refer to different events.
