> Weighted SRD of every column. One weight per object (row). Position weights (see position_weights()); "dcg" or "topk" emphasise the top of the ranking.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.weighted_srd.html

# srdkit.weighted.weighted_srd

srdkit.weighted.weighted_srd(*X*, *reference='mean'*, *object_weights=None*, *position='uniform'*, *k=None*, *top='low'*, *ties='average'*, *n_sim=0*, *random_state=None*, ***reference_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/weighted.html#weighted_srd)

Weighted SRD of every column.

Parameters:

**object_weights**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

One weight per object (row).

**position**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Position weights (see [`position_weights()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.weighted.position_weights.html#srdkit.weighted.position_weights)); `"dcg"` or `"topk"` emphasise the top of the ranking.

**top**{“low”, “high”}

Which end of the rank scale is the “top”: rank 1 (`"low"`, e.g. the smallest error) or rank `n` (`"high"`, e.g. the largest score).

**n_sim**[`int`](https://docs.python.org/3/builtins/functions.html#int)

If positive, a permutation null distribution with `n_sim` draws is attached to every column (`result.meta["null"]`) together with lower-tail p-values (`result.meta["p_lower"]`).

Returns:

`SRDResult`

`srd` holds the weighted distances, `srd_max` the largest attainable one.
