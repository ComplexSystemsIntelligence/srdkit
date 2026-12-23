> Factorial ANOVA (type II sums of squares). Long table, one row per observation. Response column (scaled SRD values). Factor columns; all object/categorical columns except the response by default.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.anova.anova.html

# srdkit.anova.anova

srdkit.anova.anova(*data*, *response='srd'*, *factors=None*, *interactions=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/anova.html#anova)

Factorial ANOVA (type II sums of squares).

Parameters:

**data**`DataFrame`

Long table, one row per observation.

**response**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Response column (scaled SRD values).

**factors**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Factor columns; all object/categorical columns except the response by default.

**interactions**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Highest order of interactions (all by default).

Returns:

`DataFrame``with``df`, `SS`, `MS`, `F`, `p``and``eta2_partial``per` term.

## Examples using `srdkit.anova.anova`

!

[A worked example: the indicators of the CWTS Leiden Ranking](https://complexsystemsintelligence.github.io/srdkit/auto_examples/04_decision/plot_08_leiden_ranking.html)

A worked example: the indicators of the CWTS Leiden Ranking
