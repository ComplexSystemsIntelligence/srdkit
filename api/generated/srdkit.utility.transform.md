> Apply single-attribute utilities column by column. utilities is a transformation name, a callable, or a mapping {column: name or callable}.

Source: https://complexsystemsintelligence.github.io/srdkit/api/generated/srdkit.utility.transform.html

# srdkit.utility.transform

srdkit.utility.transform(*X*, *utilities='minmax'*, *directions=None*)[[source]](https://complexsystemsintelligence.github.io/srdkit/_modules/srdkit/utility.html#transform)

Apply single-attribute utilities column by column.

`utilities` is a transformation name, a callable, or a mapping `{column:nameorcallable}`. `directions` (`{column:"min"/"max"}`) reverses utilities of indicators to be minimized (`1-u` for utilities on [0, 1], `-u` otherwise).
