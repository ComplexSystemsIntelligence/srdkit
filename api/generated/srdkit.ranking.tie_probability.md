> Share of tied adjacent positions in the sorted vector, as in the rSRD package. A vector of length n has n-1 adjacent positions; the tie probability is the number of positions occupied by equal neighbours divided by n-1.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.tie_probability.html

# srdkit.ranking.tie_probability

srdkit.ranking.tie_probability(*x*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/ranking.html#tie_probability)

Share of tied adjacent positions in the sorted vector, as in the rSRD package.

A vector of length $n$ has $n-1$ adjacent positions; the tie probability is the number of positions occupied by equal neighbours divided by $n-1$.

```
>>> tie_probability([1, 2, 2, 3, 4, 4, 4])
0.5

```

## Examples using `srdkit.ranking.tie_probability`

!

[Ties, rank conventions and soft ranks](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_03_ties_and_ranks.html)

Ties, rank conventions and soft ranks
