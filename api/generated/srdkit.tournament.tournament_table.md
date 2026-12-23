> Tournament table of the columns of X compared row by row. Rows = criteria, columns = alternatives. Preferred direction of every row (default: larger is better).

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.tournament.tournament_table.html

# srdkit.tournament.tournament_table

srdkit.tournament.tournament_table(*X*, *directions=None*, *weights=None*, *kind='pwr'*, *threshold=0.0*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/tournament.html#tournament_table)

Tournament table of the columns of `X` compared row by row.

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame`

Rows = criteria, columns = alternatives.

**directions**[`None`](https://docs.python.org/3/builtins/constants.html#None), “max”, “min”, `or`[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of` +1/-1

Preferred direction of every row (default: larger is better).

**weights**[sequence](https://docs.python.org/3/glossary.html#term-sequence), `optional`

Row weights (normalized to sum 1; equal by default).

**kind**{“pwr”, “spwr”}

Crisp comparisons (1, 1/2, 0) or the graded dominance of sPWR.

**threshold**[`float`](https://docs.python.org/3/builtins/functions.html#float)

For `kind="pwr"`: differences up to `threshold` times the row range count as ties (0 = strict comparison).

Returns:

`DataFrame`

$T_{ab}$ with $T_{ab}+T_{ba}=1$ and zero diagonal.

```
>>> :obj:`T` = :obj:`tournament_table`\([[3, 1, 2], [2, 1, 3]])
    ..

```

```
>>> :obj:`T.round`\(2):obj:`.values.tolist`\()
    ..

```

[[0.0, 1.0, 0.5], [0.0, 0.0, 0.0], [0.5, 1.0, 0.0]]
