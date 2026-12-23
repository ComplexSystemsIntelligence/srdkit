> Build the reference vector (or one reference per column for "loo-*"). The input matrix (without the reference column). "mean", "median", "min", "max" (row rules); "mixed" (a row rule per row given in row_methods);

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.reference.make_reference.html

# srdkit.reference.make_reference

srdkit.reference.make_reference(*X*, *method='mean'*, ***, *weights=None*, *row_methods=None*, *trim=0.1*, *ties='average'*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/reference.html#make_reference)

Build the reference vector (or one reference per column for `"loo-*"`).

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame`, `shape` (`n_objects`, `n_solutions`)

The input matrix (without the reference column).

**method**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`callable()`](https://docs.python.org/3/builtins/functions.html#callable) or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

`"mean"`, `"median"`, `"min"`, `"max"` (row rules); `"mixed"` (a row rule per row given in `row_methods`); `"trimmed"` (trimmed mean, `trim` fraction cut at both ends); `"weighted"` (weighted mean with `weights`); `"geometric"`; `"borda"` (mean rank); `"consensus"`/`"footrule"` (footrule-optimal consensus ranking); `"kemeny"`; `"pc1"` (first principal component of the standardized columns, oriented to correlate positively with the mean); `"loo-mean"`, `"loo-median"`, `"loo-min"`, `"loo-max"` (leave-one-out, returns an `(n,m)` matrix); a callable applied to every row; or an external vector of length `n`.

Returns:

[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (n,) `or` (`n`, `m`)

Examples

```
>>> X = np.array([[1., 2.], [3., 5.], [2., 2.]])
>>> make_reference(X, "mean").tolist()
[1.5, 4.0, 2.0]
>>> make_reference(X, "mixed", row_methods=["min", "max", "mean"]).tolist()
[1.0, 5.0, 2.0]

```
