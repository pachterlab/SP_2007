# Corrections to the interpretation of the AMAP results

[Article](https://doi.org/10.1093/bioinformatics/btl311) · [Illustrated report](../review/AMAP.pdf) · [Table calculations](../reproduction/comparison.csv)

These are retrospective notes maintained with the code. Both corrections leave the published AMAP scores unchanged.

**Equation (1).** At gap factor zero, the objective is proportional to the expected number of correctly aligned pairs. Expected sensitivity divides by the number of reference pairs *before* taking the expectation. When that number varies, the two criteria can rank alignments in opposite orders. The fixed denominator of alignment metric accuracy avoids this problem. [Two-position example](../review/README.md#expected-count-and-expected-sensitivity) · [Proofs and bound](../math/theorem.pdf)

**Results and Table 1.** AMAPsn has the highest published pooled sensitivity (43.3%) without false positives. Its specificity is 39.1%, below Align-m at 45.4%, default AMAP at 59.7% and AMAPsp at 78.1%. The highest specificity belongs to AMAPsp. [Table 1](../data/journal.csv)

## Unresolved comparisons

The [review](../review/) separately documents differences between the archived comparator runs and the journal tables, the [T-Coffee marker in the submitted Figure 3](../reproduction/AMAP-Figure-3.pdf), and the distinction between points on an interpolated line and measured alignments. The archive does not establish which comparator results should replace any published cells.
