> Comparison of ranks with random numbers (randomization test of SRD). An SRD result, or a data matrix (then srdkit.srd() is called with reference and srd_kwargs).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.validation.crrn.html

# srdkit.validation.crrn

srdkit.validation.crrn(*result*, *reference='mean'*, *method='auto'*, *alpha=0.05*, *per_column=True*, *n_sim=100000*, *random_state=None*, ***srd_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/validation.html#crrn)

Comparison of ranks with random numbers (randomization test of SRD).

Parameters:

**result**`SRDResult` or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

An SRD result, or a data matrix (then `srdkit.srd()` is called with `reference` and `srd_kwargs`).

**method**{“auto”, “exact”, “enumerate”, “monte-carlo”, “normal”}

How the null distribution is obtained (see `srdkit.null_distribution()`).

**alpha**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Error level of both tails (5% gives the XX1 and XX19 limits).

**per_column**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Use the exact distribution of every column’s own tie pattern (default). With `False` a single distribution (tie-free solution, the reference’s tie pattern) is used for all columns, as on the classical SRD plots.

Examples

```
>>> import numpy as np
>>> rng = np.random.default_rng(1)
>>> y = np.arange(12.0)
>>> X = np.column_stack([y + rng.normal(0, 1, 12), rng.normal(0, 1, 12), -y])
>>> crrn(X, reference=y).table["verdict"].tolist()
['similar', 'random', 'reversed']

```
