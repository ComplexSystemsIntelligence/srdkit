> Cross-validated SRD values. Reference specification; an aggregated reference is recomputed on the retained rows of every fold, an external one is subset.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.cross_validate.html

# srdkit.validation.cross_validate

srdkit.validation.cross_validate(*X*, *reference='mean'*, *scheme='random'*, *n_folds=7*, *n_repeats=1*, *ties='average'*, *random_state=None*, *reference_kwargs=None*, *measure='srd'*, ***srd_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#cross_validate)

Cross-validated SRD values.

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame`

The input matrix.

**reference**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`callable()`](https://docs.python.org/3/builtins/functions.html#callable) or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Reference specification; an aggregated reference is recomputed on the retained rows of every fold, an external one is subset.

**scheme**{“random”, “kfold”, “contiguous”, “loo”, “bootstrap”, “5x2”}

`"random"`: every fold leaves out $\lceil n/k\rceil$ randomly chosen rows (repeated Monte Carlo resampling; the folds may overlap, as in the rSRD package). `"kfold"`: a random partition into `n_folds` groups, each left out once. `"contiguous"`: the same with contiguous blocks in the given row order (stratified when the rows are sorted). `"loo"`: leave-one-out. `"bootstrap"`: `n_folds` bootstrap samples of the rows. `"5x2"`: `n_folds` random halvings (5 in the original tests); the SRD values of the complementary halves are kept for the Dietterich and Alpaydin tests.

**n_folds**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Number of folds (7 or 8 are the usual choices for SRD).

**n_repeats**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Repetitions of `"kfold"`/`"contiguous"`/`"random"` with new random splits.

**measure**{“srd”, “dne”, “dnm”} `or`[`float`](https://docs.python.org/3/builtins/functions.html#float) or [`callable()`](https://docs.python.org/3/builtins/functions.html#callable)

The cross-validated measure: SRD (default), the value-based DnE or DnM of Héberger (2026) (a float gives the general $L_p$ version), or a callable `f(sub,reference)->Series` of normalized values.

Returns:

[`CVResult`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.CVResult.html#srdkit.validation.CVResult)
