> Criteria weights (normalized to sum to one); equal by default. Preference function(s) (see preference()). Thresholds q, p, s of the preference functions.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.promethee.html

# srdkit.promethee.promethee

srdkit.promethee.promethee(*X*, *weights=None*, *functions='usual'*, *params=None*, *directions=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/promethee.html#promethee)

Promethee I/II flows.

Parameters:

**X**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `DataFrame` (`alternatives``x``criteria`)

**weights**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

Criteria weights (normalized to sum to one); equal by default.

**functions**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list) or [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Preference function(s) (see [`preference()`](https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.promethee.preference.html#srdkit.promethee.preference)).

**params**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of``dicts` or [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`of``dicts`

Thresholds `q`, `p`, `s` of the preference functions.

**directions**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list) or [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

`"max"` (default) or `"min"` per criterion.
