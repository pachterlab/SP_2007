# What does sequence annealing optimize?

[**Read the proofs (PDF)**](theorem.pdf) · [LaTeX](theorem.tex) · [Exact checks](verify.py) · [Output](results.txt) · [Original paper](https://doi.org/10.1093/bioinformatics/btl311)

This note develops results beyond the 2007 paper. The paper supplies the objective, ratio rule and elementary ratio-of-sums lemma. The statements below concern the idealized dynamic rule and posterior objectives. We make no priority claim relative to later work.

## One run, all gap factors

Each greedy merge joins two columns and creates an internal node of a binary tree. At the end, every remaining column has such a tree, possibly just a single leaf. A cut chooses how far to split each tree, independently on different branches.

**Theorem 1.** With fixed pair weights, strictly positive gap costs, all legal merges reconsidered and a fixed tie order, the greatest available match-to-gap ratio never increases. For each gap factor $g\geq 0$, taking all merges with ratio above $g$ maximizes the score over **every cut** of this forest. No feasible coarsening improves the result.

The point of comparing all cuts is that one could undo a merge in one branch while keeping a later merge in another. The proof charges each matched pair to its least common ancestor. The resulting score is the sum of the positive merge gains, an upper bound attained by the threshold cut.

The guarantee concerns the forest made by this greedy run. Page 3 gives a sufficient condition for global optimality and a two-sequence example where the greedy expected match count is only $5/(4n)$ of optimal. The article's implementation also uses sparse candidates and finite-precision arithmetic.

## Expected sensitivity

**Theorem 4.** If the random reference has between $a$ and $b$ matched pairs, with $a>0$, optimizing expected correct pair count instead of expected sensitivity loses at most $(b-a)/(b+a)$ in expected sensitivity. The bound is sharp. This comparison assumes both objectives are optimized exactly over the same candidates. It does not bound greedy search error.

Page 4 also shows why ordinary match probabilities alone cannot recover the optimal prediction. Two reference distributions have identical match and gap probabilities but different optimal predictions for expected sensitivity.

## Check the examples

Run `python3 math/verify.py` from the repository root. The script uses rational arithmetic. It enumerates legal alignments on five small sequence-length patterns and checks 1,719 thresholds under 219 posterior laws. Of the 957 cuts examined, 249 fall outside the corresponding greedy paths. The script also checks the counterexamples and the sharpness construction. The general proofs are in the note.

Run `make notes` to rebuild both PDFs with pdfLaTeX. This note was prepared with Codex in December 2026 as part of the retrospective review.
