> The consensus framework of Héberger (2026b) for a fair comparison of alternatives. Rows = criteria, columns = alternatives (the SRD orientation). Gold standard of the reference-based methods (SRD, DnE, DnM, CEpW, WtpW);

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.fair_comparison.html

# srdkit.framework.fair_comparison

srdkit.framework.fair_comparison(*X*, *reference='mean'*, *methods=('SRD','DnE','DnM','HM','CEpW','WtpW','PWR')*, *extra=None*, *test='wilcoxon'*, *pairs='neighbors'*, *correction=None*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/framework.html#fair_comparison)

The consensus framework of Héberger (2026b) for a fair comparison of alternatives.

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame`

Rows = criteria, columns = alternatives (the SRD orientation).

**reference**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)

Gold standard of the reference-based methods (SRD, DnE, DnM, CEpW, WtpW); row means, maxima, minima or mixed rules as in `srdkit.srd()`.

**methods**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Any subset of `("SRD","DnE","DnM","HM","CEpW","WtpW","PWR")`.

**extra**`DataFrame`, `optional`

Further ranks (alternatives x methods, 1 = best), e.g. TOPSIS or VIKOR.

**test, pairs, correction**

Pairwise comparison of the alternatives ([`pairwise_alternatives()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.pairwise_alternatives.html#srdkit.framework.pairwise_alternatives)).

****kwargs**

Passed to [`method_scores()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.method_scores.html#srdkit.framework.method_scores) (`directions`, `value_scaling`, `ties`…).

Returns:

[`FairComparison`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.framework.FairComparison.html#srdkit.framework.FairComparison)

`ranks` (alternatives x methods), `consensus` (mean rank, standard deviation, consensus rank), `friedman`, `pairwise` tests, `kendall` distances of the methods, `methods` (sum of Kendall distances, leave-one-method-out displacement of the consensus, mean absolute $z$-score), `adjacent` (optimal axis order and its total) and `zscores`.
