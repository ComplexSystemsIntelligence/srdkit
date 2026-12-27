> Weights taken from the data: SRD-based weighting. Most MCDM methods need criterion weights, and the choice of a weighting scheme is itself a subjective decision: the many “objective” schemes (entropy, standard deviation, CRITIC…

Source: https://complexsystemsintelligence.github.io/srdkit/api/weights.html

# Weights from the data

Weights taken from the data: SRD-based weighting.

Most MCDM methods need criterion weights, and the choice of a weighting scheme is itself a subjective decision: the many “objective” schemes (entropy, standard deviation, CRITIC, …) give different rankings, so choosing among them is subjective again (Héberger, 2026). SRD needs no weights, but it can supply them from the structure of the data (Gere, Szakál and Héberger, 2022): the columns are ranked and grouped by SRD, the groups get reversed-rank weights (with three groups 3/6, 2/6 and 1/6, best group first), and the weights are used to build a weighted reference — or handed to another MCDM method as its criterion weights.

The functions below implement this idea in several variants:

- [`srd_weights()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.srd_weights.html#srdkit.weights.srd_weights) — weights of the columns from their SRD ranking or SRD grouping (reversed group rank as in the paper, reversed rank, or the complement of the scaled SRD);

- [`group_srd_values()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.group_srd_values.html#srdkit.weights.group_srd_values) — one-dimensional grouping of SRD values by explicit cut points, by the largest gaps or by the optimal partition into `k` groups (Fisher’s exact 1-D clustering);

- [`weighted_reference_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.weighted_reference_srd.html#srdkit.weights.weighted_reference_srd) — SRD against the weighted reference;

- [`self_weighted_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.self_weighted_srd.html#srdkit.weights.self_weighted_srd) — the iteration *SRD → weights → weighted reference → SRD* until the weights stop changing (new: a fixed point of the data-driven weighting);

- [`criterion_weights()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.criterion_weights.html#srdkit.weights.criterion_weights) — weights of the criteria of an MCDM decision matrix from an SRD analysis of the criteria, for the weighted MCDM methods.

SRD-based weights, weighted references, self-consistent weighting, criterion weights.

## Classes

| [`SelfWeightedResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.SelfWeightedResult.html#srdkit.weights.SelfWeightedResult)(result, weights, history, ...) | Result of [`self_weighted_srd()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.self_weighted_srd.html#srdkit.weights.self_weighted_srd). |
|---|---|

## Functions

| [`group_srd_values`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.group_srd_values.html#srdkit.weights.group_srd_values)(values[, cuts, k, gap]) | Group SRD values along the line (1 = group of the smallest values). |
|---|---|
| [`srd_weights`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.srd_weights.html#srdkit.weights.srd_weights)(result_or_X[, reference, ...]) | Data-driven weights of the columns from an SRD analysis. |
| [`weighted_reference_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.weighted_reference_srd.html#srdkit.weights.weighted_reference_srd)(X, weights[, method]) | SRD against the weighted reference (weighted row mean, or weighted median with `method="median"`). |
| [`self_weighted_srd`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.self_weighted_srd.html#srdkit.weights.self_weighted_srd)(X[, reference, scheme, k, ...]) | Iterate SRD → data-driven weights → weighted reference → SRD to a fixed point (new). |
| [`criterion_weights`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weights.criterion_weights.html#srdkit.weights.criterion_weights)(D[, directions, ...]) | Criterion weights for the MCDM methods of [`srdkit.mcda`](https://complexsystemsintelligence.github.io/srdkit/api/mcda.html#module-srdkit.mcda), taken from the data. |
