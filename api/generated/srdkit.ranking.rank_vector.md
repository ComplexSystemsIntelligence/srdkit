> Ranks of a 1-D array (1 = smallest when ascending). Treatment of equal values. "average" gives mid-ranks (the SRD convention); "random" breaks ties at random.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.rank_vector.html

# srdkit.ranking.rank_vector

srdkit.ranking.rank_vector(*x*, *ties='average'*, *ascending=True*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/ranking.html#rank_vector)

Ranks of a 1-D array (1 = smallest when `ascending`).

Parameters:

**x**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

The values.

**ties**{“average”, “min”, “max”, “dense”, “ordinal”, “random”}

Treatment of equal values. `"average"` gives mid-ranks (the SRD convention); `"random"` breaks ties at random.

**ascending**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Rank in ascending order (default) or descending order.

**random_state**[`int`](https://docs.python.org/3/builtins/functions.html#int), `Generator` or [`None`](https://docs.python.org/3/builtins/constants.html#None)

Used by `ties="random"`.

Examples

```
>>> rank_vector([32, 52, 44, 44, 47]).tolist()
[1.0, 5.0, 2.5, 2.5, 4.0]

```

## Examples using `srdkit.ranking.rank_vector`

!

[Ties, rank conventions and soft ranks](https://complexsystemsintelligence.github.io/srdkit/auto_examples/01_basics/plot_03_ties_and_ranks.html)

Ties, rank conventions and soft ranks
