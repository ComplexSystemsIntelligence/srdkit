> Matrix factorization-based multi-objective ranking with SRD (NMF-SRD). With many objectives the Pareto front saturates: almost every solution is non-dominated.

Source: https://complexsystemsintelligence.github.io/srdkit/api/nmf.html

# NMF-SRD

Matrix factorization-based multi-objective ranking with SRD (NMF-SRD).

With many objectives the Pareto front saturates: almost every solution is non-dominated. Abonyi, Ipkovich, Dörgő and Héberger (2023) reduce the $n$ objectives to $p\ll n$ aggregated ones by non-negative matrix factorization,

$$
\min_{\mathbf W\ge0,\ \mathbf H\ge0}\ \lVert\mathbf X-\mathbf W\mathbf H\rVert_F^2
\;+\;\alpha\lVert\mathbf W\rVert_F^2\;+\;\beta\sum_k\lVert\mathbf h_k\rVert_2^2 ,
$$

whose non-negative loadings never mix negatively correlated objectives (unlike PCA), so that the Pareto front of the scores $\mathbf W$ is meaningful. Ranks are the layers of non-dominated sorting of $\mathbf W$. SRD with the row-maximum reference selects the objectives: those ranked like random numbers or reversely are removed before the factorization, and SRD validates the result.

[`nmf()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.nmf.html#srdkit.nmf.nmf) implements the multiplicative updates of Lee and Seung (1999) with the $L_2$ penalties of eq. 11 of the paper; [`nmf_srd_ranking()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.nmf_srd_ranking.html#srdkit.nmf.nmf_srd_ranking) runs the whole procedure.

Matrix factorization-based many-objective ranking.

## Functions

| [`nmf`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.nmf.html#srdkit.nmf.nmf)(X[, n_components, alpha, beta, ...]) | Non-negative matrix factorization `X~WH`with optional L2 penalties. |
|---|---|
| [`select_objectives_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.select_objectives_srd.html#srdkit.nmf.select_objectives_srd)(X[, reference, alpha, ...]) | Remove the objectives that SRD ranks randomly or reversely (iteratively). |
| [`nmf_srd_ranking`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.nmf_srd_ranking.html#srdkit.nmf.nmf_srd_ranking)(X[, n_components, ...]) | The NMF-SRD multi-objective ranking of Abonyi et al. (2023). |
| [`pca_pareto_ranking`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.nmf.pca_pareto_ranking.html#srdkit.nmf.pca_pareto_ranking)(X[, n_components]) | The PCA alternative used for comparison in the paper (scores may mix conflicting objectives). |
