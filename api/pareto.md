> Pareto fronts, non-dominated sorting and post-Pareto analysis with SRD. A solution dominates another if it is at least as good in every objective and strictly better in one.

Source: https://complexsystemsintelligence.github.io/srdkit/api/pareto.html

# Pareto analysis

Pareto fronts, non-dominated sorting and post-Pareto analysis with SRD.

A solution dominates another if it is at least as good in every objective and strictly better in one. Removing the non-dominated set repeatedly gives the “onion” layers of non-dominated sorting (Deb et al., 2002), the ranking used on the NMF-reduced objectives by Abonyi, Ipkovich, Dörgő and Héberger (2023). The relative entropy of the layer sizes measures how evenly a ranking spreads the solutions over its ranks (their eq. 13):

$$
\mathrm{RE}(D)=\frac{\sum_r \frac{D(r)}{N}\log\frac{D(r)}{N}}{\log(1/N)} .
$$

Post-Pareto analysis (Lourenço and Lebensztajn, 2018) has to pick one solution of a Pareto set; [`post_pareto_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.post_pareto_srd.html#srdkit.pareto.post_pareto_srd) ranks the Pareto solutions with several MCDM methods, uses SRD to find which methods agree with their consensus, and uses the transposed SRD problem to pick the solution that is consistently at the top.

Non-dominated sorting, relative entropy, hypervolume, post-Pareto SRD.

## Functions

| [`dominates`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.dominates.html#srdkit.pareto.dominates)(a, b) | Whether `a`dominates `b`(maximization). |
|---|---|
| [`nondominated_layers`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.nondominated_layers.html#srdkit.pareto.nondominated_layers)(F[, directions]) | Non-dominated sorting: layer index of every solution (0 = Pareto front), maximization by default. |
| [`pareto_front`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.pareto_front.html#srdkit.pareto.pareto_front)(F[, directions]) | Boolean mask of the non-dominated solutions. |
| [`relative_entropy`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.relative_entropy.html#srdkit.pareto.relative_entropy)(ranks) | Relative entropy of the rank (layer) frequencies, eq. |
| [`hypervolume`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.hypervolume.html#srdkit.pareto.hypervolume)(F[, reference_point, ...]) | Hypervolume dominated by the Pareto front (maximization); exact in 2-D, Monte Carlo above. |
| [`post_pareto_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.pareto.post_pareto_srd.html#srdkit.pareto.post_pareto_srd)(F[, weights, directions, ...]) | Post-Pareto selection with SRD. |
