# Reproduction notes

Each condition comprises 634 groups. The compact input holds one row per group and configuration, for 11,412 rows. The workbook stores two directions. We retain the direction with program2 set to reference. hH1 and hH2 count predicted and reference pairs. hH12 counts shared pairs and hID12 shared singletons. The n+m field is total residue weight. group means and ratios of sums are computed separately. Times are compared apart from scores. The parser targets the specific field order of the two pivot caches in this workbook. Program identifiers and the equation (1) counterexample are recorded in check.py.

[Journal tables](../data/journal.csv) · [Cell-by-cell comparison](comparison.csv) · [Group counts](../data/groups.csv.gz) · [Workbook extraction](extract.py)

## Commands

Run from the repository root. The check needs only Python 3.9 or later. Redrawing the figure requires Matplotlib 3.9 or later.

```sh
python3 reproduction/check.py
python3 reproduction/plot.py
```

[Software tests and dependencies](../software/README.md) · [Coverage and limitations](../review/README.md)
