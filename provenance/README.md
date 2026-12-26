# Sources and coverage

[Article](https://doi.org/10.1093/bioinformatics/btl311) · [PubMed 17237099](https://pubmed.ncbi.nlm.nih.gov/17237099/) · [Source hashes](sources.csv) · [Repository file hashes](manifest.csv)

Records accessed on 26 December 2026. No linked correction changing the audited items was found in the bibliographic records and targeted title searches checked. This was a bounded search. The correction directory contains a private draft.

## Original materials

- [journal tables (viewed)](https://citeseerx.ist.psu.edu/document?doi=0b7a66134d0a6a4264421ae28d2f72a895ab79a5&repid=rep1&type=pdf)

The contents of the 2006 submission are preserved as TeX, bibliography, class files and EPS figures. Run sh manuscript/build.sh from the repository root with TeX Live. The re-typeset page breaks differ from the submission. Use the journal version for all citations and tables. In particular, the published DIALIGN-T and CLUSTALW numbers include revisions.

The source manifest identifies files consulted, including originals retained outside the repository. Archived timestamps are file dates, not evidence of the date of an experiment. The new calculations, audit figures and review are retrospective. No new license is asserted over archived materials. Software notices remain with the respective files.

## What was examined

| Material | Coverage |
|---|---|
| Figures 1–3 | Submission source and artwork retrieved. Diagram, algorithm, and pooled specificity versus sensitivity compared. A new plot uses table configurations, not the full trajectory in Fig. 3. |
| Equation (1) and Tables 1–2 | Journal text and all 234 published numerical cells checked. The author PDF, also mirrored as reading_1.pdf, is an earlier version. |
| AMAP and SABmark | Version 2.0 compiled and tested. Counts recovered from both workbook caches. No archival guarantee of the binary or final comparator runs. |

## Review procedure

The PPPR checklist at revision `193a2fd0eb7f68f9ef55bece7af02fa235c8d139` guided the review. Checks included record and attachment inventory, figure and table references, repeated passages, image comparisons, reported statistics, mathematical definitions, available code and source versions. Embedded images were screened by decoded hashes and visual feature matching with reflection. Small raster elements and vector artwork can evade this screen.

The numerical screen used eight-value windows, shifts and several transformations, with a separate check for common random seeds 0, 1, 42, 123, 1234 and 12345. Short, rounded, categorical and derived data limit interpretation. These are candidate screens. The direct calculations carry more weight.

The numeric screens used the journal table values. The author PDF and a teaching mirror agree byte for byte. They count as one draft. The worksheet is a pivot summary. The cache is what makes the group-level reproduction possible.
