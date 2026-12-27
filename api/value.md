> Value-based SRD: sums of Euclidean and Manhattan distance differences (DnE, DnM). The rank transformation makes SRD robust and scale-free but discards the size of the differences.

Source: https://complexsystemsintelligence.github.io/srdkit/api/value.html

# DnE and DnM

Value-based SRD: sums of Euclidean and Manhattan distance differences (DnE, DnM).

The rank transformation makes SRD robust and scale-free but discards the size of the differences. Héberger (2026) extended SRD to the *non-ranking* environment. With $T_{\min}$ and $T_{\max}$ the smallest and largest elements of the input matrix extended by the reference column $\mathbf{y}$, and $v_i=\max(y_i-T_{\min},\,T_{\max}-y_i)$ the largest possible deviation in row $i$, the measures of column $k$ are

$$
D_nE_k = \frac{\sqrt{\sum_i (x_{ki}-y_i)^2}}{\sqrt{\sum_i v_i^2}},\qquad
D_nM_k = \frac{\sum_i |x_{ki}-y_i|}{\sum_i v_i},
$$

both between 0 and 1. Their randomization test fills the interval $[T_{\min},T_{\max}]$ with uniformly distributed random numbers (the distributions are slightly biased: DnE upwards, DnM downwards). The input must be on a common scale (the columns are compared directly), which is why the measures suit small data tables of scores, accuracies or rank-like values.

As additions this module offers a permutation null distribution (the column’s values are reassigned to the rows at random, which keeps their empirical distribution) and the general $L_p$ version.

Value-based SRD of Héberger (2026): definitions, randomization and permutation tests.

## Functions

| [`value_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.value_srd.html#srdkit.value.value_srd)(X[, reference, p, scaling]) | Value-based SRD (DnM for `p=1`, DnE for `p=2`, Chebyshev for `p=inf`). |
|---|---|
| [`dne`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.dne.html#srdkit.value.dne)(X[, reference]) | Sum of Euclidean distance differences, DnE (Héberger, 2026). |
| [`dnm`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.dnm.html#srdkit.value.dnm)(X[, reference]) | Sum of absolute Manhattan distance differences, DnM (Héberger, 2026). |
| [`value_null`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.value_null.html#srdkit.value.value_null)(result[, method, n_sim, column, ...]) | Null distribution of a value-based SRD (normalized units, scale 1). |
| [`value_crrn`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.value_crrn.html#srdkit.value.value_crrn)(result[, method, alpha, n_sim, ...]) | Randomization test of DnE/DnM values; returns a [`srdkit.validation.CRRNResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CRRNResult.html#srdkit.validation.CRRNResult). |
| [`pairwise_value_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.pairwise_value_srd.html#srdkit.value.pairwise_value_srd)(X[, p]) | Value-based dissimilarity of every pair of columns (each column as reference in turn). |
