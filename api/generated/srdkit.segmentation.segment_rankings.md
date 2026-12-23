> Optimal segmentation of a sequence of rankings into stable regimes. Row t holds the scores (or ranks) of the n objects at time t; every row is ranked.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.segmentation.segment_rankings.html

# srdkit.segmentation.segment_rankings

srdkit.segmentation.segment_rankings(*seq*, *n_segments=None*, *max_segments=8*, *min_size=2*, *consensus='footrule'*, *ascending=True*, *n_perm=19*, *alpha=0.05*, *random_state=0*, *index=None*, *objects=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/segmentation.html#segment_rankings)

Optimal segmentation of a sequence of rankings into stable regimes.

Parameters:

**seq**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `shape` (`T`, `n`)

Row `t` holds the scores (or ranks) of the `n` objects at time `t`; every row is ranked.

**n_segments**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Number of segments; selected by a permutation test when `None`: the largest `K` whose cost reduction over `K-1` exceeds the `1-alpha` quantile of the reductions obtained after shuffling the time order.

**consensus**{“footrule”, “borda”}

Segment consensus (exact footrule median or mean-rank).
