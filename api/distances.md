> Rank distances: the generalized SRD family. SRD is the L_1 (footrule) distance between a rank vector and the reference ranks.

Source: https://complexsystemsintelligence.github.io/srdkit/api/distances.html

# Rank distances

Rank distances: the generalized SRD family.

SRD is the $L_1$ (footrule) distance between a rank vector and the reference ranks. Replacing the footrule by another distance between rankings gives a family of SRD-like measures, all usable with `srdkit.srd()` (`distance=...`), `srdkit.pairwise_srd()` and `srdkit.crrn()`:

| name | definition | maximum |
|---|---|---|
| `footrule` | $\sum_i \|r_i-q_i\|$ (SRD) | $\lfloor n^2/2\rfloor$ |
| `spearman` | $\sum_i (r_i-q_i)^2$ | $n(n^2-1)/3$ |
| `euclidean` | $\sqrt{\sum_i (r_i-q_i)^2}$ | $\sqrt{n(n^2-1)/3}$ |
| `kendall` | discordant pairs (+1/2 per pair tied in one ranking only) | $n(n-1)/2$ |
| `cayley` | minimum number of transpositions, $n-\#\text{cycles}$ | $n-1$ |
| `ulam` | $n-$ longest increasing subsequence | $n-1$ |
| `hamming` | number of objects with different ranks | $n$ |
| `chebyshev` | $\max_i \|r_i-q_i\|$ | $n-1$ |

Metric properties. Without ties the footrule, the Euclidean, Kendall, Cayley, Ulam, Hamming and Chebyshev distances are metrics on permutations; the Spearman distance $\sum_i (r_i-q_i)^2$ is not (it is a squared Euclidean distance and violates the triangle inequality), its square root is. The same holds for distances derived from correlation coefficients ([`correlation_distance()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.correlation_distance.html#srdkit.distances.correlation_distance)): $1-\rho$ and $(1-\rho)/2$ are proportional to the Spearman distance and are not metrics, $\sqrt{(1-\rho)/2}$ is; $(1-\tau)/2$ is the scaled Kendall distance (a metric without ties, but not with the $\tau_b$ correction for ties); $1-|\rho|$, $1-\rho^2$, $1-|\tau|$ and $1-\tau^2$ are not metrics, since they give distance zero to a ranking and its reverse. [`check_metric()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.check_metric.html#srdkit.distances.check_metric) verifies such statements by brute force for small `n`.

Comparisons of SRD with Kendall’s and Spearman’s coefficients are reported by Héberger and Škrbić (2012) and Sipos et al. (2018); the latter also combine the Cayley distance with the footrule. Top-*k* lists follow Fagin, Kumar and Sivakumar (2003); position- and element-weighted footrules follow Kumar and Vassilvitskii (2010) and are in [`srdkit.weighted`](https://complexsystemsintelligence.github.io/srdkit/api/weighted.html#module-srdkit.weighted).

Footrule, Spearman, Kendall, Cayley, Ulam, Hamming, Chebyshev, top-k and combinations.

## Functions

| [`footrule`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.footrule.html#srdkit.distances.footrule)(r, q) | Spearman's footrule (SRD): sum of absolute rank differences. |
|---|---|
| [`spearman`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.spearman.html#srdkit.distances.spearman)(r, q) | Sum of squared rank differences (the numerator of Spearman's rho). |
| [`euclidean`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.euclidean.html#srdkit.distances.euclidean)(r, q) | Euclidean ($L_2$) rank distance, the square root of the Spearman distance (a metric). |
| [`kendall`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.kendall.html#srdkit.distances.kendall)(r, q) | Kendall (Kemeny) distance: discordant pairs, and 1/2 for every pair tied in exactly one ranking. |
| [`cayley`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.cayley.html#srdkit.distances.cayley)(r, q) | Cayley distance: minimum number of transpositions turning one ranking into the other. |
| [`ulam`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.ulam.html#srdkit.distances.ulam)(r, q) | Ulam distance: `n` minus the length of the longest increasing subsequence. |
| [`hamming`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.hamming.html#srdkit.distances.hamming)(r, q) | Number of objects whose ranks differ. |
| [`chebyshev`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.chebyshev.html#srdkit.distances.chebyshev)(r, q) | Largest absolute rank difference. |
| [`lp_distance`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.lp_distance.html#srdkit.distances.lp_distance)(p) | The $L_p$ rank distance `(sum\|r-q\|^p)^(1/p)` as a function. |
| [`topk_footrule`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.topk_footrule.html#srdkit.distances.topk_footrule)(r, q, k[, location, ascending]) | Footrule between two top-*k* lists with location parameter $\ell$ (Fagin et al., 2003). |
| [`cayley_footrule`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.cayley_footrule.html#srdkit.distances.cayley_footrule)(r, q[, lam]) | Convex combination of the normalized footrule and Cayley distances (between 0 and 1). |
| [`correlation_distance`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.correlation_distance.html#srdkit.distances.correlation_distance)([kind, transform]) | A distance derived from a rank correlation coefficient, as a function `f(r,q)`. |
| [`check_metric`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.check_metric.html#srdkit.distances.check_metric)(distance[, n, ties, tol]) | Brute-force check of the metric axioms of a rank distance for small `n`. |
| [`get_distance`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.get_distance.html#srdkit.distances.get_distance)(distance) | Return `(function,name)` for a distance name or callable. |
| [`distance_max`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.distance_max.html#srdkit.distances.distance_max)(name, n) | Largest value of a rank distance for `n` objects without ties (normalizing constant). |
| [`distance_matrix`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.distance_matrix.html#srdkit.distances.distance_matrix)(R[, distance]) | Pairwise distance matrix between the columns of a rank matrix. |
