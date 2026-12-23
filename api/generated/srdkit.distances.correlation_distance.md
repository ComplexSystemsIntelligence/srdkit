> A distance derived from a rank correlation coefficient, as a function f(r, q). kind: "spearman" (ρ, Pearson correlation of the mid-ranks) or "kendall" (τ_b). transform:

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.correlation_distance.html

# srdkit.distances.correlation_distance

srdkit.distances.correlation_distance(*kind='spearman'*, *transform='half'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distances.html#correlation_distance)

A distance derived from a rank correlation coefficient, as a function `f(r,q)`.

`kind`: `"spearman"` ($\rho$, Pearson correlation of the mid-ranks) or `"kendall"` ($\tau_b$). `transform`:

| `transform` | distance | range | metric? |
|---|---|---|---|
| `"one-minus"` | $1-c$ | $[0,2]$ | no for $\rho$; for $\tau$ only without ties |
| `"half"` | $(1-c)/2$ | $[0,1]$ | no for $\rho$; for $\tau$ only without ties |
| `"sqrt"` | $\sqrt{(1-c)/2}$ | $[0,1]$ | yes for $\rho$; for $\tau$ without ties [[*]] |
| `"abs"` | $1-\|c\|$ | $[0,1]$ | no (reversed ranking at 0) |
| `"square"` | $1-c^2$ | $[0,1]$ | no (reversed ranking at 0) |

The rescaled coefficient $(c+1)/2$ lies in $[0,1]$; one minus it is the `"half"` transform. Without ties $1-\rho = 6\sum_i d_i^2/(n(n^2-1))$ is proportional to the squared Euclidean distance of the rank vectors, which is why only its square root satisfies the triangle inequality, and $(1-\tau)/2$ is the number of discordant pairs divided by $n(n-1)/2$, the scaled Kendall (inversion) distance.

[[*]]

With ties no violation was found for $n\le4$ by [`check_metric()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distances.check_metric.html#srdkit.distances.check_metric), which is not a proof.

## Examples using `srdkit.distances.correlation_distance`

!

[The generalized SRD family: other rank distances](https://complexsystemsintelligence.github.io/srdkit/auto_examples/03_family/plot_01_rank_distances.html)

The generalized SRD family: other rank distances
