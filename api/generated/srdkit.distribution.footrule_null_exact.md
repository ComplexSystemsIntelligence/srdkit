> Exact null distribution of Σ_i |x_π(i)-y_i| for any tie patterns. Rank (or value) vectors of the solution and of the reference; only their tie patterns matter. None means no ties.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.distribution.footrule_null_exact.html

# srdkit.distribution.footrule_null_exact

srdkit.distribution.footrule_null_exact(*x=None*, *y=None*, *n=None*, *exact=False*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/distribution.html#footrule_null_exact)

Exact null distribution of $\sum_i |x_{\pi(i)}-y_i|$ for any tie patterns.

Parameters:

**x, y**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or [`None`](https://docs.python.org/3/builtins/constants.html#None)

Rank (or value) vectors of the solution and of the reference; only their tie patterns matter. `None` means no ties.

**n**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Number of objects (needed if both `x` and `y` are `None`).

**exact**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

Return integer counts (Python integers, summing to `n!`) in `SRDDistribution.counts`; otherwise floating point is used throughout.

Examples

```
>>> d = footrule_null_exact(n=4, exact=True)
>>> d.values.tolist(), d.counts
([0.0, 2.0, 4.0, 6.0, 8.0], [1, 3, 7, 9, 4])

```
