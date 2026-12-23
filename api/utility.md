> Utility function-based SRD (uSRD). Ipkovich, Héberger, Sebestyén and Abonyi (2024) observed that the transformation applied to the data before SRD and the rule that fuses the reference are, in decision-analytic terms…

Source: https://complexsystemsintelligence.github.io/srdkit/api/utility.html

# Utility-based SRD

Utility function-based SRD (uSRD).

Ipkovich, Héberger, Sebestyén and Abonyi (2024) observed that the transformation applied to the data before SRD and the rule that fuses the reference are, in decision-analytic terms, *single-attribute utility functions*$u_j$ and a *multi-attribute utility function*. The utility-based SRD of indicator $j$ is

$$
\mathrm{uSRD}_j=\sum_{i=1}^{N}\bigl|\operatorname{rank}(u_j(x_{ij}))-\operatorname{rank}(\rho_i)\bigr|,
$$

where the reference $\rho_i$ aggregates the utilities of row $i$:

- additive: $\rho_i=\sum_j w_j u_j(x_{ij})$ (utilities on a common range, additive independence);

- multiplicative: $1+\omega\rho_i=\prod_j(1+\omega w_j u_j(x_{ij}))$, with the scaling constant $\omega$ solving $1+\omega=\prod_j(1+\omega w_j)$ (mutual utility independence; $\omega=0$ is the additive case);

- preferential: $\rho_i=\max_j w_j u_j(x_{ij})$;

- conjunctive (min) and disjunctive (max).

A strictly increasing utility leaves the ranks of its indicator unchanged ([`is_rank_preserving()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.is_rank_preserving.html#srdkit.utility.is_rank_preserving), eq. 1 of the paper) and influences uSRD only through the reference; non-monotone utilities such as target-is-best desirabilities change the ranks themselves. The module provides the transformation catalogue of the paper (min-max, p-norm min-max, compare with leader, level, standardization, Pareto scaling, unit length, rank, rank-normalization, log, Box-Cox, Yeo-Johnson, logistic) together with empirical-distribution (quantile) utilities and the Derringer-Suich and Harrington desirability functions.

Transformations, desirabilities and aggregations of uSRD.

## Functions

| [`minmax`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.minmax.html#srdkit.utility.minmax)(x) | Min-max scaling to [0, 1]. |
|---|---|
| [`minmax_p`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.minmax_p.html#srdkit.utility.minmax_p)(x[, p]) | Min-max scaling in the p-norm: `(x-min)/\|\|x-min\|\|_p`. |
| [`compare_with_leader`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.compare_with_leader.html#srdkit.utility.compare_with_leader)(x) | `x/max(x)`. |
| [`level_scale`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.level_scale.html#srdkit.utility.level_scale)(x) | `(x-mean)/mean`. |
| [`standardize`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.standardize.html#srdkit.utility.standardize)(x) | z-scores. |
| [`pareto_scale`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.pareto_scale.html#srdkit.utility.pareto_scale)(x) | `(x-mean)/sqrt(std)`. |
| [`unit_length`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.unit_length.html#srdkit.utility.unit_length)(x) | `x/\|\|x\|\|_2`. |
| [`log_center`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.log_center.html#srdkit.utility.log_center)(x) | `log10(x)-mean(log10(x))` (positive data). |
| [`boxcox`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.boxcox.html#srdkit.utility.boxcox)(x[, lam]) | Box-Cox transformation (positive data); `lam=None` estimates it by maximum likelihood. |
| [`yeojohnson`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.yeojohnson.html#srdkit.utility.yeojohnson)(x[, lam]) | Yeo-Johnson transformation; `lam=None` estimates it by maximum likelihood. |
| [`logistic`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.logistic.html#srdkit.utility.logistic)(x[, center, scale]) | Logistic (sigmoid) utility `1/(1+exp(-(x-center)/scale))` (defaults: median and IQR/2). |
| [`ecdf`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.ecdf.html#srdkit.utility.ecdf)(x) | Empirical cumulative distribution function value of every element (a quantile utility). |
| [`derringer`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.derringer.html#srdkit.utility.derringer)(x, low, high[, kind, target, s, t]) | Derringer-Suich desirability. |
| [`derringer_percentile`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.derringer_percentile.html#srdkit.utility.derringer_percentile)(x[, lower, upper, kind, s]) | Derringer desirability with the zone limits set at percentiles of the data. |
| [`harrington`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.harrington.html#srdkit.utility.harrington)(x, low, high[, kind]) | Harrington's one-sided desirability $\exp(-\exp(-z))$, with `low` and `high` mapped to the desirabilities 0.2 and 0.8 (`kind="smaller"` mirrors it). |
| [`transform`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.transform.html#srdkit.utility.transform)(X[, utilities, directions]) | Apply single-attribute utilities column by column. |
| [`is_rank_preserving`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.is_rank_preserving.html#srdkit.utility.is_rank_preserving)(u, x) | Eq. |
| [`multiplicative_constant`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.multiplicative_constant.html#srdkit.utility.multiplicative_constant)(weights) | Scaling constant $\omega$ of the multiplicative utility, $1+\omega=\prod_j(1+\omega w_j)$. |
| [`aggregate`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.aggregate.html#srdkit.utility.aggregate)(U[, method, weights]) | Aggregate a utility matrix row by row into the reference (gold standard). |
| [`usrd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.usrd.html#srdkit.utility.usrd)(X[, utilities, aggregation, weights, ...]) | Utility function-based SRD (Ipkovich et al., 2024). |
