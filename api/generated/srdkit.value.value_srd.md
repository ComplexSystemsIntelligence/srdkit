> Value-based SRD (DnM for p=1, DnE for p=2, Chebyshev for p=inf). Input matrix on a common scale. Reference specification (see srdkit.make_reference()).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.value.value_srd.html

# srdkit.value.value_srd

srdkit.value.value_srd(*X*, *reference='mean'*, *p=1.0*, *scaling=None*, ***reference_kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/value.html#value_srd)

Value-based SRD (DnM for `p=1`, DnE for `p=2`, Chebyshev for `p=inf`).

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame`

Input matrix on a common scale.

**reference**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`callable()`](https://docs.python.org/3/builtins/functions.html#callable) or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Reference specification (see `srdkit.make_reference()`).

**p**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Order of the distance.

**scaling**{[`None`](https://docs.python.org/3/builtins/constants.html#None), “range”, “standard”, “row-range”, “row-standard”}

Optional scaling applied *before* the reference is built: of the columns (`"range"`, `"standard"`) or of the rows (`"row-range"`, `"row-standard"`), the latter puts criteria of different units on a common scale. The original measures use the raw values.
