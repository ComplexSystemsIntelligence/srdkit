# Changelog

## 1.0 (2026-11-29)

First public release, together with the documentation and the book
*Sum of Ranking Differences in Python: The srdkit toolbox*.
The book is available in three editions built from the same LaTeX source:
PDF, EPUB and a web edition (https://complexsystemsintelligence.github.io/srdkit/book/)
whose figures link to the example scripts and open them in Google Colab.

**The published SRD methods**

- SRD with mid-ranks for ties, every data-fusion reference (mean, median,
  minimum, maximum, mixed row rules, trimmed, weighted, geometric, mean rank),
  normalization by the theoretical or attainable maximum, pairwise SRD.
- CRRN randomization test, cross-validation (random, k-fold, contiguous,
  leave-one-out, bootstrap, 5x2) with Wilcoxon, Dietterich and Alpaydin tests,
  SRD-ANOVA with post hoc tests.
- Weighted and top-k SRD, rank distances (Kendall, Cayley, Ulam, Hamming,
  Spearman, Chebyshev, Cayley-footrule), the value-based DnE and DnM with their
  randomization test and cross-validation, utility-based SRD (uSRD).
- Promethee II, P-SRD, GAIA, sparse GAIA and P-PFA; NMF-SRD many-objective
  ranking; post-Pareto analysis; MCDM methods and their SRD consensus.
- SRD-ordered parallel coordinates with the deviation angle; model-merit
  fusion; consensus outliers; SRD-ROC; PCM and GPCM with the conditional exact
  and Williams' tests.
- SRD-derived weights and weighted references; the COVAT heatmap; the
  seven-method consensus framework for fair comparison (SRD, DnE, DnM, HM,
  CEpW, WtpW, power-weakness ratio).

**New in srdkit**

- Exact null distribution of SRD for any number of objects and any tie
  pattern (dynamic programme over a sweep), exact moments with ties.
- Footrule-optimal (assignment) and Kemeny consensus references,
  leave-one-out references.
- Corrected resampled t-test, Friedman test with critical differences,
  compact letter display, power analysis.
- Soft ranks, exact normalization of weighted SRD, permutation null of DnE
  and DnM, row scaling for value-based SRD.
- Self-consistent data-driven weights, SRD-based criterion weights,
  proficiency-test z-scores and leave-one-method-out diagnostics.
- SRD maps and constellations, travelling-salesman orderings of parallel
  coordinates, segmentation of ranking sequences and range-dependent agreement,
  diagnostics, criteria reduction and one-call reports.
