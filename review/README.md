# AMAP · post-publication review

[Published article](https://doi.org/10.1093/bioinformatics/btl311) · [PDF report](AMAP.pdf) · [Proposed corrections](../correction/README.md) · [Calculations](../reproduction/README.md)

The archived counts reproduce every AMAP score in the two tables. They also expose differences for two comparator programs. Separately, an equation in the paper optimizes an expected count that need not give the highest expected sensitivity.

![Pooled scores by method. A difference between the workbook and the article can reflect different versions or runs.](../reproduction/comparison.png)

## Findings

### Equation (1). Expected counts and expected fractions

With gap factor zero, summing posterior match probabilities gives the expected number of correct pairs, up to a constant. The developer score divides that number by the number of pairs in the reference. Under a posterior over references, the denominator can vary. The ranking can change.

### A two-position counterexample

Let the reference be A, matching positions (1,1) and (2,2), with probability 0.4. Otherwise it is B, matching only (1,2). These are valid alignments of two strings of length two. Predicting A gives 0.8 expected correct pairs and B gives 0.6. Their expected developer scores are 0.4 and 0.6. Equation (1) favors A and expected sensitivity favors B. The AMA denominator, in contrast, depends only on the fixed sequence lengths.

### Results and Table 1. Specificity

The text attributes both highest pooled sensitivity and highest specificity to AMAPsn. Its pooled sensitivity is 43.3%. Its specificity is 39.1%, below Align-m at 45.4%, default AMAP at 59.7% and AMAPsp at 78.1%. The different settings illustrate a tradeoff. This correction follows directly from the published table.

## Checks and interpretation

### Hidden workbook records

The March 2006 workbook has two visible pivot tables. Cache streams 0003 and 0004 each contain the same selected counts for nine configurations across 1,268 groups. There are 209 Twilight and 425 Superfamily groups in each of the two conditions. We keyed comparisons by group and checked reference denominators and lengths.

### Scores recalculated from counts

Sensitivity and specificity divide shared pairs by reference and predicted pairs, respectively. AMA counts two residues per shared pair and one per shared gap assignment. We computed the per-group means and pooled ratios separately. The archived convention assigns one to an empty fraction. All 72 AMAP scores and all six AMAP times round as printed. Across programs 184/216 scores and 10/18 timings agree.

### What changed for the other programs

All 24 T-Coffee scores and eight ProbCons scores differ. With false positives the cached pooled T-Coffee sensitivity is 41.07% versus 26.7% in Table 2. This would reverse its ranking against AMAPsn at 35.7%. The workbook predates publication. It does not establish which comparator run supplied the final values. No replacement of those values is proposed.

### Algorithm and implementation

The ratio-of-sums lemma follows by weighting each ratio by its positive denominator. It bounds a merged ratio by the larger old ratio. AMAP 2.0 implements the ratio threshold in MultiSequenceDag.h. At line 745 it can compare against the top of an empty queue after popping the last entry. A guarded copy reaches that branch on a one-column example. No effect on the published runs is established.

### Data and image screening

The numeric screens used the journal table values. The author PDF and a teaching mirror agree byte for byte. They count as one draft. The worksheet is a pivot summary. The cache is what makes the group-level reproduction possible.

### Limits

The cached counts allow rescoring but do not regenerate alignments. The official DOI record, a journal-layout copy and the earlier submission were distinguished. The submission differs in several cells. No original T-Coffee command log or complete SABmark run history was recovered.

### Disclosures and independence

The paper acknowledges NSF and NIH support. The two authors evaluated their own software. No commercial interest was established by the paper, funding text or original software notice. The AMAP README describes the distribution as public domain.

The review was prepared with Codex for an author of the paper. The authors’ archived materials and the journal can share a common source. Agreement between those files establishes consistency, not external replication. The disclosure check was limited to the article, acknowledgments and associated materials. The [record and coverage notes](../provenance/README.md) identify the boundaries of the review.
