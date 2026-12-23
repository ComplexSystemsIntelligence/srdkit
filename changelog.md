> Release history of srdkit: new methods, changes and fixes in every version.

Source: https://complexsystemsintelligence.github.io/srdkit/changelog.html

# Changelog

## Changelog

### 1.2 (2026-12-23)

**Fixed**

- `crrn` and `similarity_groups` used the null distribution of average ranks for every tie rule. With `ties="min"`, `"max"` or `"dense"` the permuted ranks are now the actual ones, for the exact, enumerated, Monte Carlo and normal null distributions, and the p-values equal the enumeration of all permutations.

- The distance buffer of the exact dynamic programme is large enough for dense ranks.

**Added**

- `srdkit.distribution.Ranks` marks a vector whose rank values, not only its tie pattern, enter `null_distribution`.

**Results that may change:** p-values and verdicts of `crrn`, and `similarity_groups`, for tied data with `ties` other than `"average"`. The default `ties="average"` and every number of the book and the gallery are unchanged.

### 1.1 (2026-11-29)

Revisions after the review of Károly Héberger.

**Discreteness and notation**

- `SRDDistribution.brackets()` returns the two attainable values on both sides of the 5% and 95% points (outer: still significant, inner: no longer); `percentiles()` reports their midpoint by default (`method="mid"`; the 1.0 convention is `method="ppf"`). `percentile_table()` adds the brackets and the lattice step `2/floor(n^2/2)`.

- SRD plots draw the 5% and 95% points as pairs of dashed lines at the bracketing values, labelled “5%” and “95%” (XX1 and XX19 in the SRD literature).

- “Scaled SRD” instead of “normalized SRD” in the texts; `SRDResult.scaled` and `SRDDistribution.scaled_values` are aliases of the old attribute names.

**Rank distances**

- `distances.euclidean` (square root of the Spearman distance, a metric), `distances.correlation_distance` (1-c, (1-c)/2, sqrt((1-c)/2), 1-|c|, 1-c^2 for Spearman’s rho and Kendall’s tau) and `distances.check_metric`, a brute-force check of the metric axioms over all permutations or weak orders.

**Data and examples**

- `datasets.load_bundesliga`: the football example of the rSRD package (reproduced exactly); `datasets.load_leiden_ranking`: 1176 universities of the CWTS Leiden Ranking 2020 under full and fractional counting.

- New gallery examples: the Bundesliga worked example and the indicators of the Leiden Ranking with an SRD-ANOVA of full against fractional counting.

**Figures**

- Labels no longer overlap: SRD plots move names to a row with leaders when they would collide (also with the percentile labels) and recompute the layout when fonts are enlarged; GAIA biplots merge coinciding criteria and place the other labels apart; parallel-coordinate axis names, constellation labels and cross-validation marks are spread apart.

**Book**

- Discreteness of SRD (even values, lattice step for odd and even n, exact mean 2/3 for odd n), the normal curve as an approximation only, the footrule coincides with SRD only without ties, the kernel of the soft ranks, distances from correlation coefficients and their metric properties, multicriteria and multiobjective problems treated together, an outlook on multi-way data, and new references (Koziol 2013, Berry and Mielke 1997, Costa and Lourenço 2026, Zafari, Ekin and Ruggeri 2026, PARAFAC and Tucker3).

### 1.0 (2026-11-29)

First public release, together with the documentation and the book *Sum of Ranking Differences in Python: The srdkit toolbox*. The book is available in three editions built from the same LaTeX source: PDF, EPUB and a web edition (https://complexsystemsintelligence.github.io/srdkit/book/) whose figures link to the example scripts and open them in Google Colab.

**The published SRD methods**

- SRD with mid-ranks for ties, every data-fusion reference (mean, median, minimum, maximum, mixed row rules, trimmed, weighted, geometric, mean rank), normalization by the theoretical or attainable maximum, pairwise SRD.

- CRRN randomization test, cross-validation (random, k-fold, contiguous, leave-one-out, bootstrap, 5x2) with Wilcoxon, Dietterich and Alpaydin tests, SRD-ANOVA with post hoc tests.

- Weighted and top-k SRD, rank distances (Kendall, Cayley, Ulam, Hamming, Spearman, Chebyshev, Cayley-footrule), the value-based DnE and DnM with their randomization test and cross-validation, utility-based SRD (uSRD).

- Promethee II, P-SRD, GAIA, sparse GAIA and P-PFA; NMF-SRD many-objective ranking; post-Pareto analysis; MCDM methods and their SRD consensus.

- SRD-ordered parallel coordinates with the deviation angle; model-merit fusion; consensus outliers; SRD-ROC; PCM and GPCM with the conditional exact and Williams’ tests.

- SRD-derived weights and weighted references; the COVAT heatmap; the seven-method consensus framework for fair comparison (SRD, DnE, DnM, HM, CEpW, WtpW, power-weakness ratio).

**New in srdkit**

- Exact null distribution of SRD for any number of objects and any tie pattern (dynamic programme over a sweep), exact moments with ties.

- Footrule-optimal (assignment) and Kemeny consensus references, leave-one-out references.

- Corrected resampled t-test, Friedman test with critical differences, compact letter display, power analysis.

- Soft ranks, exact normalization of weighted SRD, permutation null of DnE and DnM, row scaling for value-based SRD.

- Self-consistent data-driven weights, SRD-based criterion weights, proficiency-test z-scores and leave-one-method-out diagnostics.

- SRD maps and constellations, travelling-salesman orderings of parallel coordinates, segmentation of ranking sequences and range-dependent agreement, diagnostics, criteria reduction and one-call reports.
