> Classical multicriteria decision making (MCDM) scores. SRD is often used to compare the rankings produced by different MCDM methods and to find their consensus: Lourenço and Lebensztajn (2018) applied it to eight methods in…

Source: https://complexsystemsintelligence.github.io/srdkit/api/mcda.html

# MCDM methods

Classical multicriteria decision making (MCDM) scores.

SRD is often used to compare the rankings produced by different MCDM methods and to find their consensus: Lourenço and Lebensztajn (2018) applied it to eight methods in post-Pareto analysis, and Héberger and co-workers showed that SRD with the row-average reference agrees with the consensus of desirability, quality loss, weighted Tchebycheff, MOORA and other methods. This module provides compact implementations so that such comparisons run inside the package: [`mcda_scores()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.mcda_scores.html#srdkit.mcda.mcda_scores) returns an (alternatives x methods) table of scores in which larger is always better; it can be passed directly to `srdkit.srd()`.

All methods take `directions` (`"max"`/`"min"` per criterion) and `weights` (equal by default).

Eleven classical MCDM methods and objective weighting schemes.

## Functions

| [`saw`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.saw.html#srdkit.mcda.saw)(X[, weights, directions]) | Simple additive weighting on min-max normalized criteria. |
|---|---|
| [`wpm`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.wpm.html#srdkit.mcda.wpm)(X[, weights, directions]) | Weighted product model (positive data): product of `(x/max)^w` (benefit) and `(min/x)^w` (cost). |
| [`topsis`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.topsis.html#srdkit.mcda.topsis)(X[, weights, directions]) | TOPSIS closeness coefficient (vector normalization, Euclidean distances). |
| [`vikor`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.vikor.html#srdkit.mcda.vikor)(X[, weights, directions, v]) | VIKOR; the score is `-Q` (larger is better). |
| [`moora`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.moora.html#srdkit.mcda.moora)(X[, weights, directions]) | MOORA ratio system: weighted vector-normalized benefits minus costs. |
| [`tchebycheff`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.tchebycheff.html#srdkit.mcda.tchebycheff)(X[, weights, directions]) | Weighted Tchebycheff distance to the ideal point on normalized criteria (score = -distance). |
| [`desirability_index`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.desirability_index.html#srdkit.mcda.desirability_index)(X[, weights, directions, eps]) | Weighted geometric mean of linear (Derringer, s = 1) desirabilities. |
| [`quality_loss`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.quality_loss.html#srdkit.mcda.quality_loss)(X[, weights, directions]) | Taguchi-type quadratic quality loss from the ideal (score = -loss). |
| [`borda`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.borda.html#srdkit.mcda.borda)(X[, weights, directions]) | Weighted Borda count: weighted sum of the criterion ranks (larger = better). |
| [`copeland`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.copeland.html#srdkit.mcda.copeland)(X[, weights, directions]) | Copeland score: weighted pairwise majority wins minus losses. |
| [`promethee_ii`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.promethee_ii.html#srdkit.mcda.promethee_ii)(X[, weights, directions, ...]) | Promethee II net flow (see [`srdkit.promethee`](https://complexsystemsintelligence.github.io/srdkit/api/promethee.html#module-srdkit.promethee)). |
| [`objective_weights`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.objective_weights.html#srdkit.mcda.objective_weights)(X[, method, directions]) | Classical "objective" criterion weights of a decision matrix (rows = alternatives). |
| [`mcda_scores`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.mcda_scores.html#srdkit.mcda.mcda_scores)(X[, weights, directions, methods]) | Scores of several MCDM methods (columns), larger is better for every method. |
| [`mcda_ranks`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.mcda.mcda_ranks.html#srdkit.mcda.mcda_ranks)(X[, weights, directions, methods]) | Ranks (1 = best) of the alternatives by several MCDM methods. |
