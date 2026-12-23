> Brute-force check of the metric axioms of a rank distance for small n. All permutations of n objects (ties=False) or all weak orders written as mid-rank vectors, without the all-tied one (ties=True), are compared pairwise.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.check_metric.html

# srdkit.distances.check_metric

srdkit.distances.check_metric(*distance*, *n=5*, *ties=False*, *tol=1e-09*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distances.html#check_metric)

Brute-force check of the metric axioms of a rank distance for small `n`.

All permutations of `n` objects (`ties=False`) or all weak orders written as mid-rank vectors, without the all-tied one (`ties=True`), are compared pairwise. Returns the number of rankings, the number of pairs of different rankings at distance zero (identity of indiscernibles), the number of violated triangle inequalities `d(a,c)>d(a,b)+d(b,c)` and the largest excess. Symmetry is checked as well.

## Examples using `srdkit.distances.check_metric`

!

[The generalized SRD family: other rank distances](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_01_rank_distances.html)

The generalized SRD family: other rank distances
