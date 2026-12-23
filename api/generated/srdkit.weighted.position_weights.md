> Position weights delta_1..delta_n (position 1 = rank 1). kind: "uniform"; "linear" (n, n-1,..., 1); "dcg" (1/log_base(l+1), the discount of discounted cumulative gain); "reciprocal" (1/l);

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.position_weights.html

# srdkit.weighted.position_weights

srdkit.weighted.position_weights(*n*, *kind='uniform'*, *k=None*, *base=2.0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/weighted.html#position_weights)

Position weights `delta_1..delta_n` (position 1 = rank 1).

`kind`: `"uniform"`; `"linear"` (`n,n-1,...,1`); `"dcg"` (`1/log_base(l+1)`, the discount of discounted cumulative gain); `"reciprocal"` (`1/l`); `"topk"` (1 for the first `k` positions, 0 after); or an array of length `n`.

## Examples using `srdkit.weighted.position_weights`

!

[Weighted and top-k SRD](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_02_weighted_and_topk.html)

Weighted and top-k SRD
