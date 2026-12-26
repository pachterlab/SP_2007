# Reproducing the SABmark results for AMAP

[Illustrated review (PDF)](AMAP.pdf) · [Paper](https://doi.org/10.1093/bioinformatics/btl311) · [Corrections](../correction/) · [All calculations](../reproduction/) · [Mathematical note](../math/)

## Recovered results

We recovered 11,412 group-by-configuration records from the March 2006 Excel workbook. Its two pivot caches agree on the selected counts. Both benchmark conditions have the same number of groups, 209 Twilight and 425 Superfamily. We checked the group identifiers, reference denominators and total sequence lengths across methods.

**The three AMAP settings reproduce 72 of 72 published scores and six of six average runtimes.** This includes the paper’s main result about alignment metric accuracy (AMA). Default AMAP leads without false positives (59.6%) and AMAPsp leads with them (91.4%). AMAPsp has the highest pooled specificity both times. Of the six pooled comparisons, the leader changes only for sensitivity with false positives.

![Published and recalculated pooled specificity and sensitivity](../reproduction/comparison.png)

The group scores were computed as shared pairs divided by reference pairs for sensitivity, and shared pairs divided by predicted pairs for specificity. AMA counts two residues per shared pair and one per shared gap assignment, divided by the total residue count across sequence pairs. The workbook assigns one to an empty fraction. We compared means of group scores separately from ratios of pooled counts. The average times come from the saved timing records. The original source builds and passes a short example. We did not reconstruct all historical benchmark runs from the input sequences.

## Which comparisons change?

Across all programs, 184/216 scores and 10/18 times agree. The score differences involve all 24 T-Coffee entries and eight ProbCons entries. The workbook predates publication and does not identify the final comparator runs.

| Pooled sensitivity | T-Coffee, journal | T-Coffee, workbook | AMAPsn, both |
| --- | ---: | ---: | ---: |
| Table 1, without false positives | 39.4% | 43.07% | 43.3% |
| Table 2, with false positives | 26.7% | 41.07% | 35.7% |

The first comparison narrows the AMAPsn lead from 3.9 to about 0.2 percentage points. The second reverses the ranking. The [submitted Figure 3](../reproduction/AMAP-Figure-3.pdf) concerns **only the first comparison**. Its T-Coffee square lies 0.4 pixels from the workbook point and 33.7 pixels from Table 1. The source EPS and the bitmap extracted from the author PDF agree pixel for pixel. We could not independently check the final journal artwork.

The paper also describes an AMAP line that dominates all competitors. An interpolated line can pass above and to the left of another method even if no recorded setting does. Among [52 archived AMAP settings](../reproduction/pooled.csv), none exceeds Align-m in both measures. Align-m gives 35.172% sensitivity and 45.382% specificity. The setting `amap_0.25` gives 35.658% and 45.305%, and `amap_tgf_0` gives 34.724% and 46.115%. This check cannot rule out unrecorded settings.

## Specificity in the Results text

The paper attributes both highest sensitivity and highest specificity to AMAPsn. In Table 1 its pooled sensitivity is indeed highest at 43.3%. Its specificity of 39.1% trails Align-m at 45.4%, default AMAP at 59.7% and AMAPsp at 78.1%. The archived counts confirm these published numbers.

## Expected count and expected sensitivity

Consider two strings of length two. With probability 0.4 the reference is A, matching (1,1) and (2,2). With probability 0.6 it is B, matching only (1,2).

| Prediction | Expected correct pairs | Expected fraction of reference pairs recovered |
| --- | ---: | ---: |
| A | 0.8 | 0.4 |
| B | 0.6 | 0.6 |

Equation (1) at zero gap factor favors A, whereas expected sensitivity favors B. The reference denominator varies. AMA has a fixed denominator for given lengths. This issue in the interpretation of the objective does not affect scores against fixed references. [Exact calculation](../reproduction/check.py) · [Further results and proofs](../math/)

## Implementation

The dynamic ratio calculation in [MultiSequenceDag.h](../software/amap-2.0/MultiSequenceDag.h#L219-L250) uses sums of match and gap weights. The paper’s weighted-average lemma bounds a combined ratio by the larger constituent ratio. Individual lower ratios can rise. The [mathematical note](../math/theorem.pdf) explains what the maximum bound guarantees for the ideal rule.

At [line 745](../software/amap-2.0/MultiSequenceDag.h#L745), the program can call `top()` after popping the last candidate. A [guarded copy](../software/queue-test.sh) reaches this comparison on a single-column example. Its effect on the published runs is unknown. The archived source remains unchanged.

## Disclosures and scope

The paper acknowledges NSF and NIH support. The two authors evaluated their own software. No commercial interest was established by the article, funding text or original software notice. The AMAP README describes the distribution as public domain.

This retrospective review was prepared with Codex for a coauthor. The archived materials and the paper may share the same underlying runs. The agreement demonstrates consistency with the saved records. The [coverage notes](../provenance/) describe the other checks and limitations.
