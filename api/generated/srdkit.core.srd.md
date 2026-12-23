> Sum of ranking differences of every column of X from a reference. Rows are objects (samples, alternatives, compounds), columns are the solutions to be compared (methods, models, criteria, experts).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.srd.html

# srdkit.core.srd

srdkit.core.srd(*X*, *reference='mean'*, ***, *ties='average'*, *normalization='max'*, *distance='footrule'*, *rank_reference=True*, *ascending=True*, *soft_sigma=None*, *missing='raise'*, ***reference_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/core.html#srd)

Sum of ranking differences of every column of `X` from a reference.

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame`, `shape` (`n_objects`, `n_solutions`)

Rows are objects (samples, alternatives, compounds), columns are the solutions to be compared (methods, models, criteria, experts).

**reference**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`callable()`](https://docs.python.org/3/builtins/functions.html#callable) or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `default` “mean”

Reference specification, see `srdkit.make_reference()`. An array of length `n` is an external gold standard.

**ties**{“average”, “min”, “max”, “dense”, “ordinal”, “random”}

Rank convention for equal values (mid-ranks by default).

**normalization**{“max”, “attainable”, “leader”, “none”}

`"max"` divides by `floor(n^2/2)` (the SRD convention); `"attainable"` by the largest distance reachable with the observed tie patterns; `"leader"` by the largest SRD of the solutions (“compare with leader”, Héberger 2026); `"none"` keeps raw values (`normalized==srd`).

**distance**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [`callable()`](https://docs.python.org/3/builtins/functions.html#callable), `default` “footrule”

Rank distance; `"footrule"` is SRD. Other choices (`"kendall"`, `"spearman"`, `"cayley"`, `"ulam"`, `"hamming"`, `"chebyshev"`, or a callable `f(r,q)->float`) give the generalized SRD family of [`srdkit.distances`](https://complexsystemsintelligence.github.io/srdkit/api/distances.html#module-srdkit.distances).

**rank_reference**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), `default`[`True`](https://docs.python.org/3/builtins/constants.html#True)

Rank the reference. Set to `False` when the reference is already on the rank scale (e.g. a mean rank) and should be used as it is.

**ascending**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list) or [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Ranking direction(s) of the solutions (see `srdkit.rank_matrix()`).

**soft_sigma**[`float`](https://docs.python.org/3/builtins/functions.html#float) or [`None`](https://docs.python.org/3/builtins/constants.html#None)

If given, soft ranks with relative error `soft_sigma` replace the ranks (see [`srdkit.ranking.soft_rank_matrix()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.ranking.soft_rank_matrix.html#srdkit.ranking.soft_rank_matrix)).

**missing**{“raise”, “drop”}

Treatment of rows with missing values.

****reference_kwargs**

Passed to `srdkit.make_reference()` (`weights`, `row_methods`, `trim`).

Returns:

[`SRDResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.core.SRDResult.html#srdkit.core.SRDResult)

Examples

```
>>> import numpy as np
>>> X = np.array([[1, 3, 2], [2, 1, 3], [3, 2, 1], [4, 4, 4]], dtype=float)
>>> res = srd(X, reference=[1, 2, 3, 4])
>>> res.srd.tolist()
[0.0, 4.0, 4.0]
>>> res.srd_max
8

```
