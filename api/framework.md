> A statistically tested consensus of complementary ranking methods (fair model comparison).

Source: https://complexsystemsintelligence.github.io/srdkit/api/framework.html

# Consensus framework

A statistically tested consensus of complementary ranking methods (fair model comparison).

More than two hundred MCDM methods exist, and with the many weighting schemes almost any ranking of the alternatives can be produced by *some* method. As far as Héberger (2026a, Table 4) could establish, the classical MCDM methods have no built-in statistical validation, whereas SRD has two: the randomization test (CRRN) and the uncertainties obtained by cross-validation, which make statistical comparison of the alternatives possible. Héberger (2026b) therefore proposed a standard: a small consensus of *complementary* methods guided by parsimony, the bias–variance trade-off, different theoretical foundations and statistical testing. His seven methods fall into four groups,

- A — SRD, DnE and DnM against a gold standard (reference),

- B — the generalized pair-correlation method with the conditional exact test (CEpW) and with Williams’ $t$ test (WtpW), probability-weighted ordering,

- C — the heatmap of SRD values with every alternative serving once as the benchmark (HM, the COVAT idea of Andrić and Héberger, 2017), ordered by the column sums,

- D — the benchmark-agnostic power-eigenvector ranking (DRAPE; here the power–weakness ratio of [`srdkit.tournament`](https://complexsystemsintelligence.github.io/srdkit/api/tournament.html#module-srdkit.tournament)).

The rankings are put in the same direction (rank 1 = best), the mean ranks give the consensus and their standard deviations the variation across methods; Wilcoxon matched-pairs tests compare the alternatives and the Friedman test (with Kendall’s coefficient of concordance $W$) tests them all at once. The methods themselves are characterized by the sum of their Kendall distances, by the order of axes that minimizes the summed absolute rank differences of neighbouring methods in a parallel-coordinate plot, and by a leave-one-method-out validation. No more than thirteen methods are recommended because of rank degeneration.

[`covat()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.covat.html#srdkit.framework.covat) computes the heatmap matrix and its ordering, [`method_ranks()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.method_ranks.html#srdkit.framework.method_ranks) the rank table of the methods and [`fair_comparison()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.fair_comparison.html#srdkit.framework.fair_comparison) the whole framework. As additions the result reports proficiency-test $z$-scores of the methods (the analogy with round-robin tests is Héberger’s) and accepts further methods as extra columns.

## References

Héberger, K. (2026a). Sum of Euclidean distance differences and sum of absolute Manhattan distance differences: multicriteria decision making tools for small data tables. *Analytica Chimica Acta* 1381, 344649.

Héberger, K. (2026b). Framework for fair model comparison as standard for multicriteria decision making. *Decision Making and Analysis* 4(1), 257–283.

Andrić, F. and Héberger, K. (2017). How to compare separation selectivity of high-performance liquid chromatographic columns properly? *Journal of Chromatography A* 1488, 45–56.

The seven-method consensus of Héberger (2026) for fair comparison, COVAT heatmaps.

## Classes

| [`CovatResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.CovatResult.html#srdkit.framework.CovatResult)(matrix, sums, measure) | Every column as the benchmark of the others once (Andrić and Héberger, 2017). |
|---|---|
| [`FairComparison`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.FairComparison.html#srdkit.framework.FairComparison)(ranks, consensus, friedman, ...) | Result of [`fair_comparison()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.fair_comparison.html#srdkit.framework.fair_comparison). |

## Functions

| [`covat`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.covat.html#srdkit.framework.covat)(X[, measure, ties]) | SRD (or DnE/DnM) of every pair of columns, ordered by increasing column sums. |
|---|---|
| [`method_scores`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.method_scores.html#srdkit.framework.method_scores)(X[, reference, methods, ...]) | Raw scores of the alternatives (columns of `X`) by the consensus methods. |
| [`method_ranks`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.method_ranks.html#srdkit.framework.method_ranks)(X[, reference, methods, extra]) | Ranks (1 = best, mid-ranks for ties) of the alternatives by every method. |
| [`friedman_concordance`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.friedman_concordance.html#srdkit.framework.friedman_concordance)(R) | Friedman test of a rank table (alternatives x methods) and Kendall's $W$. |
| [`kendall_distance_matrix`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.kendall_distance_matrix.html#srdkit.framework.kendall_distance_matrix)(R) | Normalized Kendall distances $(1-\tau_b)/2$ between the columns (methods) of a rank table. |
| [`adjacent_order`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.adjacent_order.html#srdkit.framework.adjacent_order)(R) | Order of methods minimizing the summed absolute rank differences of neighbours. |
| [`pairwise_alternatives`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.pairwise_alternatives.html#srdkit.framework.pairwise_alternatives)(R[, order, pairs, ...]) | Pairwise tests of the alternatives on their ranks across the methods. |
| [`fair_comparison`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.fair_comparison.html#srdkit.framework.fair_comparison)(X[, reference, methods, ...]) | The consensus framework of Héberger (2026b) for a fair comparison of alternatives. |
